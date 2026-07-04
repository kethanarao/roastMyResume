"""
Owns the connection to the LLM and the resume-roasting pipeline itself.
Keeping this separate from app.py means it can be unit-tested or reused
(e.g. from a CLI or API) without pulling in Gradio.
"""
from datetime import datetime

import gradio as gr

from config import (
    LLM_PROVIDER,
    OLLAMA_MODEL,
    OLLAMA_BASE_URL,
    OLLAMA_TEMPERATURE,
    GROQ_API_KEY,
    GROQ_MODEL,
    GROQ_TEMPERATURE,
    MAX_RESUME_CHARS,
    MAX_JD_CHARS,
)
from pdf_utils import extract_text_from_pdf
from scoring import build_scorecard


def _make_stream_fn():
    """
    Returns a stream(prompt) -> iterator[str] function for whichever
    provider is configured. Keeping this behind one function means the
    rest of the app doesn't care which backend is in use.
    """
    if LLM_PROVIDER == "groq":
        if not GROQ_API_KEY:
            raise RuntimeError(
                "LLM_PROVIDER is 'groq' but GROQ_API_KEY is not set. "
                "Get a free key at https://console.groq.com/keys"
            )
        from groq import Groq

        client = Groq(api_key=GROQ_API_KEY)

        def stream(prompt: str):
            response = client.chat.completions.create(
                model=GROQ_MODEL,
                messages=[{"role": "user", "content": prompt}],
                temperature=GROQ_TEMPERATURE,
                stream=True,
            )
            for chunk in response:
                delta = chunk.choices[0].delta.content
                if delta:
                    yield delta

        return stream

    # default: local Ollama
    from langchain_ollama import OllamaLLM

    ollama_llm = OllamaLLM(
        model=OLLAMA_MODEL,
        base_url=OLLAMA_BASE_URL,
        temperature=OLLAMA_TEMPERATURE,
    )

    def stream(prompt: str):
        yield from ollama_llm.stream(prompt)

    return stream


llm_stream = _make_stream_fn()


def build_prompt(resume_text: str, job_description: str, tone: str) -> str:
    jd_context = ""
    if job_description and len(job_description.strip()) > 50:
        jd_context = f"""
Job Description (for ATS & relevance analysis):
{job_description[:MAX_JD_CHARS]}
"""

    return f"""
You are a senior tech recruiter. Style: witty, brutally honest, but extremely helpful.

Resume:
{resume_text[:MAX_RESUME_CHARS]}

{jd_context}

Tone: {tone}

Output format (use Markdown):
1. **Overall Roast Score:** X/10
2. **ATS Compatibility Score:** X/10 (only if a Job Description was given, otherwise omit this line)
3. **The Roast** — fun, sharp, but never mean-spirited
4. **Top 5 Actionable Improvements** (numbered list, specific and concrete)

Be specific, cite actual details from the resume, and be constructive.
"""


def roast_resume(resume_text, pdf_file, job_description, tone, history, progress=gr.Progress()):
    """
    Generator used directly as a Gradio event handler.
    Yields (output_markdown, scorecard_update, updated_history) tuples,
    streaming the roast as it's generated.
    """
    combined = (resume_text or "").strip()
    warning = None

    if pdf_file is not None:
        progress(0.1, desc="Reading PDF…")
        extracted, warning = extract_text_from_pdf(pdf_file)
        if extracted:
            combined = (extracted + "\n\n" + combined).strip() if combined else extracted

    if warning and not combined:
        yield warning, gr.update(visible=False), history
        return

    if len(combined) < 50:
        yield (
            "❌ Please provide a resume — paste the text or upload a PDF with at least a few lines.",
            gr.update(visible=False),
            history,
        )
        return

    prompt = build_prompt(combined, job_description, tone)

    progress(0.35, desc="Warming up the roast…")
    partial = ""
    try:
        for chunk in llm_stream(prompt):
            partial += chunk
            progress(0.6, desc="Roasting in progress…")
            yield partial, gr.update(visible=False), history
        progress(1.0, desc="Done!")
    except Exception as e:
        yield f"❌ Error talking to the model: {str(e)}", gr.update(visible=False), history
        return

    scorecard = build_scorecard(partial)
    timestamp = datetime.now().strftime("%H:%M:%S")
    new_history = [(timestamp, tone, partial)] + (history or [])
    yield partial, scorecard, new_history

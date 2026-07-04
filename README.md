# 🔥 RoastMyResume.ai

> Brutally honest, AI-powered resume feedback — with an ATS compatibility score, a live scorecard, and just enough sarcasm to actually make you fix your resume.

**🔗 Live** https://huggingface.co/spaces/krao21/roastmyresume

---

## What it does

Paste in a resume (or upload a PDF) and optionally a job description, and RoastMyResume.ai gives you:

- 🔥 **An overall "Roast Score"** out of 10, rendered as a visual scorecard
- 🎯 **An ATS Compatibility Score** when a job description is provided, so you know how a real applicant-tracking system would treat your resume
- 📝 **A witty, brutally honest roast** of the resume's weak spots
- ✅ **Top 5 actionable improvements** — specific, not generic advice
- 🕘 **Session history** of past roasts, so you can compare iterations
- 🎚️ **Three tone options** — Brutal but Constructive, Gentle, or Professional Roast

All feedback streams in live as it's generated, rather than making you wait for a full response.

## Tech stack

| Layer | Choice |
|---|---|
| UI | [Gradio](https://gradio.app) |
| LLM | Llama 3.1 — via [Groq](https://groq.com) (hosted) or [Ollama](https://ollama.com) (local) |
| PDF parsing | PyPDF2 |
| Hosting | Hugging Face Spaces |

The LLM backend is swappable via one environment variable (`LLM_PROVIDER`), so the same codebase runs against a local Ollama model during development and a hosted Groq model in production — no code changes required.

## Project structure

```
roast_my_resume/
├── app.py             # Gradio UI layout + event wiring
├── config.py          # All settings, via environment variables
├── llm_client.py       # LLM backend (Groq / Ollama) + prompt + roast pipeline
├── pdf_utils.py         # PDF text extraction
├── scoring.py           # Score parsing, scorecard rendering, history
├── styles.py             # Theme + CSS
├── requirements.txt
├── Dockerfile             # Optional — for self-hosted / non-Spaces deployment
├── docker-compose.yml     # Optional — bundles the app with a local Ollama container
└── .env.example
```

## Running locally

```bash
git clone <this-repo-url>
cd roast_my_resume
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # defaults to local Ollama — see below to use Groq instead
python app.py
```

By default this expects [Ollama](https://ollama.com) running locally with the model pulled:

```bash
ollama pull llama3.1
```

To use the hosted Groq backend instead (no local model needed), set in `.env`:

```
LLM_PROVIDER=groq
GROQ_API_KEY=<your key from console.groq.com>
```

## Configuration

| Variable | Default | Purpose |
|---|---|---|
| `LLM_PROVIDER` | `ollama` | `ollama` or `groq` |
| `OLLAMA_BASE_URL` | `http://localhost:11434` | Ollama server address |
| `OLLAMA_MODEL` | `llama3.1` | Local model name |
| `GROQ_API_KEY` | — | Required if `LLM_PROVIDER=groq` |
| `GROQ_MODEL` | `llama-3.1-8b-instant` | Hosted model name |
| `MAX_RESUME_CHARS` | `7000` | Resume truncation limit |
| `MAX_JD_CHARS` | `6000` | Job description truncation limit |
| `MAX_PDF_SIZE_MB` | `5` | Max accepted upload size |
| `SERVER_NAME` / `SERVER_PORT` | `0.0.0.0` / `7860` | Bind address for local/Docker runs |

## Deployment

Currently deployed on **Hugging Face Spaces** with the Groq backend (no GPU or persistent server required). A `Dockerfile` and `docker-compose.yml` are included for anyone who'd rather self-host with a local Ollama model instead.

## Roadmap / ideas

- [ ] Export roast as PDF/Markdown
- [ ] Keyword gap analysis against the job description
- [ ] Section-by-section scoring (Summary / Experience / Skills / Education)
- [ ] Dark mode

## Credits

Built by **Kethana**.
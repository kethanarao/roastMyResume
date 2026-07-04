"""
RoastMyResume.ai — entry point.
Layout and event wiring only; logic lives in llm_client / pdf_utils / scoring.
"""
import gradio as gr

from config import SERVER_NAME, SERVER_PORT, SHARE, CONCURRENCY_LIMIT
from llm_client import roast_resume
from scoring import word_count, format_history
from styles import THEME, CUSTOM_CSS, COPY_JS


def clear_all():
    return (
        "",                                   # text_input
        None,                                 # pdf_input
        "",                                   # job_desc
        "Brutal but Constructive",            # tone
        "Your roast and ATS analysis will appear here...",  # output
        gr.update(visible=False),             # scorecard_html
        [],                                    # history_state
    )


def build_app() -> gr.Blocks:
    with gr.Blocks(title="RoastMyResume.ai 🔥", theme=THEME, css=CUSTOM_CSS) as demo:

        history_state = gr.State([])

        gr.HTML("""
        <div class="brand-header">
            <h1>🔥 RoastMyResume.ai</h1>
            <p>Brutally honest AI resume feedback, served with love</p>
            <div class="tagline">by Kethana · powered by local Llama 3.1</div>
        </div>
        """)

        with gr.Row():
            with gr.Column(scale=1):
                gr.Markdown('<div class="section-title">📄 Your Resume</div>')
                pdf_input = gr.File(label="Upload Resume (PDF)", file_types=[".pdf"], type="binary")
                text_input = gr.Textbox(
                    lines=12,
                    label="Or Paste Resume Text",
                    placeholder="Paste your full resume here...",
                )
                wc = gr.Markdown("0 words", elem_classes="word-count")

                job_desc = gr.Textbox(
                    lines=5,
                    label="🎯 Job Description (optional — unlocks ATS score)",
                    placeholder="Paste the job description to get an ATS compatibility score...",
                )

                tone = gr.Radio(
                    ["Brutal but Constructive", "Gentle", "Professional Roast"],
                    value="Brutal but Constructive",
                    label="Roast Style",
                )

                with gr.Row():
                    roast_btn = gr.Button("ROAST MY RESUME 🔥", variant="primary", size="lg", elem_id="roast-btn")
                    clear_btn = gr.Button("Clear", elem_id="clear-btn")

            with gr.Column(scale=1):
                gr.Markdown('<div class="section-title">🔥 Your Roast</div>')
                scorecard_html = gr.HTML(visible=False)
                output = gr.Markdown(
                    "Your roast and ATS analysis will appear here...",
                    elem_classes="roast-output",
                )
                copy_btn = gr.Button("📋 Copy Roast", elem_id="copy-btn")

                with gr.Accordion("🕘 Session History", open=False):
                    history_view = gr.Markdown("_No past roasts yet this session._", elem_classes="history-panel")

        gr.Markdown('<div class="small-footer">Built by Kethana · your resume never leaves your machine (local Llama 3.1)</div>')

        # ---- Wiring ----
        text_input.change(fn=word_count, inputs=text_input, outputs=wc)

        roast_btn.click(
            fn=roast_resume,
            inputs=[text_input, pdf_input, job_desc, tone, history_state],
            outputs=[output, scorecard_html, history_state],
        ).then(
            fn=format_history, inputs=history_state, outputs=history_view
        )

        clear_btn.click(
            fn=clear_all,
            inputs=None,
            outputs=[text_input, pdf_input, job_desc, tone, output, scorecard_html, history_state],
        ).then(
            fn=format_history, inputs=history_state, outputs=history_view
        )

        copy_btn.click(fn=None, inputs=output, outputs=None, js=COPY_JS)

    return demo


if __name__ == "__main__":
    app = build_app()
    app.queue(default_concurrency_limit=CONCURRENCY_LIMIT)
    app.launch(
        server_name=SERVER_NAME,
        server_port=SERVER_PORT,
        share=SHARE,
    )

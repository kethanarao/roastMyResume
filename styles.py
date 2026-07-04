"""
All visual styling lives here so app.py stays readable as a pure
layout/wiring file.
"""
import gradio as gr

THEME = gr.themes.Soft(
    primary_hue="orange",
    secondary_hue="amber",
    neutral_hue="stone",
    font=[gr.themes.GoogleFont("Fredoka"), "ui-sans-serif", "system-ui"],
)

CUSTOM_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Fredoka:wght@400;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

.gradio-container {
    background: radial-gradient(circle at 15% 0%, #fff3d6 0%, #f8ecd8 45%, #f2e3c9 100%) !important;
    font-family: 'Fredoka', sans-serif !important;
}

/* ---- Header ---- */
.brand-header {
    text-align: center;
    padding: 50px 20px 42px 20px;
    background: linear-gradient(135deg, #ff7a45 0%, #e8543f 45%, #3d2317 100%);
    color: white;
    border-radius: 24px;
    margin-bottom: 26px;
    box-shadow: 0 14px 34px rgba(61, 35, 23, 0.35);
    position: relative;
    overflow: hidden;
}
.brand-header::before {
    content: "🔥";
    position: absolute;
    font-size: 140px;
    opacity: 0.08;
    top: -30px;
    right: -20px;
    transform: rotate(15deg);
}
.brand-header h1 {
    font-size: 50px;
    margin: 0 0 10px 0;
    color: #fff;
    font-weight: 700;
    letter-spacing: -0.5px;
    text-shadow: 0 3px 12px rgba(0,0,0,0.25);
}
.brand-header p {
    font-size: 19px;
    margin: 0;
    opacity: 0.95;
    font-weight: 400;
}
.brand-header .tagline {
    display: inline-block;
    margin-top: 14px;
    padding: 6px 16px;
    background: rgba(255,255,255,0.15);
    border-radius: 999px;
    font-size: 13px;
    letter-spacing: 0.3px;
}

/* ---- Cards / blocks ---- */
.block {
    border: 2px solid #e3cfa6 !important;
    border-radius: 18px !important;
    background: #fffdf8 !important;
    box-shadow: 0 4px 18px rgba(61, 35, 23, 0.06) !important;
}
.section-title {
    font-weight: 600;
    font-size: 17px;
    color: #3d2317;
    margin: 4px 0 10px 2px;
    display: flex;
    align-items: center;
    gap: 8px;
}

/* ---- Buttons ---- */
button {
    border-radius: 12px !important;
    font-weight: 600 !important;
    transition: all 0.2s ease !important;
}
#roast-btn {
    background: linear-gradient(135deg, #ff8a50, #e8543f) !important;
    border: none !important;
    color: white !important;
    font-size: 17px !important;
    box-shadow: 0 6px 16px rgba(232, 84, 63, 0.4) !important;
}
#roast-btn:hover {
    transform: translateY(-2px) scale(1.01);
    box-shadow: 0 10px 22px rgba(232, 84, 63, 0.5) !important;
}
#clear-btn, #copy-btn {
    background: #fffdf8 !important;
    border: 2px solid #e3cfa6 !important;
    color: #3d2317 !important;
}
#clear-btn:hover, #copy-btn:hover {
    background: #fbe9c9 !important;
    transform: translateY(-1px);
}

/* ---- Inputs ---- */
textarea, input[type="text"], input[type="number"] {
    border: 2px solid #e3cfa6 !important;
    border-radius: 12px !important;
    background: #fffdf8 !important;
    font-family: 'Fredoka', sans-serif !important;
}
textarea:focus, input:focus {
    border-color: #e8543f !important;
    box-shadow: 0 0 0 3px rgba(232, 84, 63, 0.12) !important;
}
.word-count {
    text-align: right;
    font-size: 12px;
    color: #a1876a;
    margin-top: -6px;
}

/* ---- Output panel ---- */
.roast-output {
    font-size: 15.5px;
    line-height: 1.6;
}
.roast-output h1, .roast-output h2, .roast-output h3 {
    color: #e8543f !important;
}
.scorecard {
    background: #fff6e6;
    border: 2px solid #f0d9a8;
    border-radius: 14px;
    padding: 16px 18px;
    margin-bottom: 14px;
}

/* ---- Misc ---- */
footer {visibility: hidden}
.small-footer {
    text-align: center;
    color: #a1876a;
    font-size: 13px;
    margin-top: 26px;
}
.history-panel {
    max-height: 260px;
    overflow-y: auto;
    font-size: 13px;
}
"""

COPY_JS = """
(text) => {
    if (!text) return;
    navigator.clipboard.writeText(text);
    return text;
}
"""

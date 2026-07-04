"""
Turns the model's free-text roast into structured scores and a
visual scorecard, plus small text-utility helpers used by the UI.
"""
import re
from typing import Optional, Tuple

import gradio as gr


def parse_scores(roast_text: str) -> Tuple[Optional[float], Optional[float]]:
    """Pull 'X/10' style scores out of the model's response."""
    overall = re.search(
        r"overall\s+roast\s+score[:\s*]*([0-9]+(?:\.[0-9])?)\s*/\s*10",
        roast_text, re.I,
    )
    ats = re.search(
        r"ats\s+compatibility\s+score[:\s*]*([0-9]+(?:\.[0-9])?)\s*/\s*10",
        roast_text, re.I,
    )
    return (
        float(overall.group(1)) if overall else None,
        float(ats.group(1)) if ats else None,
    )


def _score_bar(label: str, value: Optional[float], emoji: str) -> str:
    if value is None:
        return ""
    pct = max(0, min(100, value * 10))
    color = "#e6543f" if value < 4 else "#e8a13a" if value < 7 else "#3f9d5c"
    return f"""
    <div style="margin-bottom:14px;">
      <div style="display:flex;justify-content:space-between;font-size:14px;font-weight:600;color:#3d2b1f;margin-bottom:4px;">
        <span>{emoji} {label}</span><span>{value:g}/10</span>
      </div>
      <div style="background:#e8ddc8;border:2px solid #3d2b1f;border-radius:10px;height:16px;overflow:hidden;">
        <div style="width:{pct}%;background:{color};height:100%;transition:width 0.6s ease;"></div>
      </div>
    </div>
    """


def build_scorecard(roast_text: str):
    """Return a gr.update() for an HTML component showing score bars."""
    overall, ats = parse_scores(roast_text)
    if overall is None and ats is None:
        return gr.update(visible=False, value="")
    html = _score_bar("Roast Score", overall, "🔥") + _score_bar("ATS Compatibility", ats, "🎯")
    return gr.update(visible=True, value=f'<div class="scorecard">{html}</div>')


def word_count(text: str) -> str:
    n = len((text or "").split())
    return f"{n} words"


def format_history(history) -> str:
    if not history:
        return "_No past roasts yet this session._"
    blocks = []
    for ts, tone, text in history[:10]:
        snippet = text.strip().splitlines()[0] if text.strip() else ""
        blocks.append(f"**{ts}** · _{tone}_\n\n{snippet}\n\n---")
    return "\n\n".join(blocks)

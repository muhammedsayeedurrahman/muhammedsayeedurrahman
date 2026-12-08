"""Generate the profile README project cards (assets/cards/*.svg).

Run from the repo root: python3 scripts/build_cards.py
"""

from __future__ import annotations

import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets" / "cards"
SANS = "'Inter','Segoe UI','Helvetica Neue',Arial,system-ui,sans-serif"
AMBER = "#E79548"
ORANGE = "#DA6921"

# (name, domain label, problem and differentiator, verified stack)
PROJECTS = [
    ("ProofyX", "MULTIMODAL AI / MEDIA FORENSICS", "Detects manipulated images, video, audio and documents with a 7-model ensemble. Each verdict is explained with Grad-CAM heatmaps, FFT spectra and Error Level Analysis, and inputs are SHA-256 hashed so a result ties to the exact file.", ["Python", "PyTorch", "FastAPI", "React"]),
    ("BriefReady", "PRODUCT / WORKFLOW ENGINEERING", "Turns scattered client messages, voice notes and screenshots into a verified project brief. Every confirmed item must match the client's own words, so nothing is invented, and a locked baseline flags scope creep.", ["TypeScript", "Next.js", "Express", "PostgreSQL"]),
    ("ShadowNav", "EDGE ML / SENSOR FUSION", "Vehicle dead reckoning from phone IMU alone, holding position through GNSS blackouts. CNN+GRU speed model, evaluation harness (79 sessions, 991 scored outages) and a Kotlin Android app proved numerically identical to the Python estimator.", ["Python", "PyTorch", "Kotlin"]),
    ("Hearback", "REAL-TIME VOICE AI", "Full-duplex voice agent for clinical handovers. Tracks each fact as heard, corrected or verified, cuts stale speech on barge-in and relays only verified facts.", ["Python", "TypeScript", "Rime"]),
    ("MOGUL Logistics", "REINFORCEMENT LEARNING", "RL environment for training agents to resolve freight exceptions across India. Built on Meta OpenEnv and deployed on Hugging Face Spaces.", ["Python", "FastAPI", "Docker"]),
    ("SmartLease Edge", "ON-DEVICE AI / PRIVACY", "Offline, on-device rental move-out inspection: vision model, acoustic tap test, costing and a SHA-256-sealed PDF report. Photos never leave the phone.", ["Kotlin", "Python"]),
]


def slug(name: str) -> str:
    return name.lower().replace(" ", "-")


def defs(width: int, height: int) -> str:
    return f"""<rect width="{width}" height="{height}" rx="12" fill="#14100e"/>
  <rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="11.5" fill="none" stroke="#ffffff" stroke-opacity="0.09"/>"""


def pills(tags: list[str], x: int, y: int) -> str:
    out, cx = [], x
    for tag in tags:
        w = 14 * 2 + int(len(tag) * 7.4)
        out.append(
            f'<rect x="{cx}" y="{y}" width="{w}" height="26" rx="13" fill="{ORANGE}" fill-opacity="0.10" '
            f'stroke="{ORANGE}" stroke-opacity="0.55"/>'
            f'<text x="{cx + w / 2}" y="{y + 17.5}" text-anchor="middle" font-family="{SANS}" '
            f'font-size="12" font-weight="600" letter-spacing="0.4" fill="{AMBER}">{escape(tag)}</text>'
        )
        cx += w + 10
    return "\n  ".join(out)


def lines(text: str, width_chars: int, x: int, y: int, size: int, gap: int, fill: str) -> str:
    rows = textwrap.wrap(text, width_chars)
    return "\n  ".join(
        f'<text x="{x}" y="{y + i * gap}" font-family="{SANS}" font-size="{size}" fill="{fill}">{escape(r)}</text>'
        for i, r in enumerate(rows)
    )


def card(name: str, domain: str, desc: str, tags: list[str]) -> str:
    w, h = 600, 236
    arrow = f'<path d="M{w - 50} 46 L{w - 30} 26 M{w - 46} 26 H{w - 30} V42" fill="none" stroke="{AMBER}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(name)}">
  <title>{escape(name)}</title>
  {defs(w, h)}
  <rect x="0" y="28" width="3" height="26" fill="{ORANGE}"/>
  <text x="28" y="48" font-family="{SANS}" font-size="22" font-weight="700" fill="#f4efe9" letter-spacing="-0.3">{escape(name)}</text>
  {arrow}
  <text x="28" y="72" font-family="{SANS}" font-size="11" font-weight="600" letter-spacing="2.2" fill="{AMBER}">{escape(domain)}</text>
  {lines(desc, 74, 28, 100, 14, 21, "#a79d94")}
  {pills(tags, 28, h - 46)}
</svg>
"""


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, domain, desc, tags in PROJECTS:
        (OUT / f"{slug(name)}.svg").write_text(card(name, domain, desc, tags), encoding="utf-8")


if __name__ == "__main__":
    main()

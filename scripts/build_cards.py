"""Generate the profile README card images (assets/cards/*.svg).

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

PROJECTS = [
    ("ExplainMyXray", "Chest X-ray interpretation: 14 pathologies, region localisation and plain-language explanations on MedGemma-4B. Kaggle MedGemma Impact Challenge submission.", ["Python", "MedGemma"]),
    ("Chakravyuha", "Voice-first legal assistant that drafts complaints in Hindi, English, Tamil, Telugu and Bengali.", ["Python", "TypeScript", "ASR / TTS"]),
    ("Hearback", "Full-duplex voice agent for clinical handovers. Tracks each fact as heard, corrected or verified, cuts stale speech on barge-in and relays only verified facts.", ["Python", "TypeScript", "Rime"]),
    ("ShadowNav", "Vehicle dead reckoning from phone IMU alone, holding position through GNSS blackouts. CNN+GRU speed model, evaluation harness (79 sessions, 991 scored outages) and a Kotlin Android app proved numerically identical to the Python estimator.", ["Python", "PyTorch", "Kotlin"]),
    ("SmartLease Edge", "Offline, on-device rental move-out inspection: vision model, acoustic tap test, costing and a SHA-256-sealed PDF report. Photos never leave the phone.", ["Kotlin", "Python"]),
    ("MOGUL Logistics", "RL environment for training agents to resolve freight exceptions across India. Built on Meta OpenEnv and deployed on Hugging Face Spaces.", ["Python", "FastAPI", "Docker"]),
    ("LAWTRIX", "Compliance engine for Indian MSME payment laws: deadline tracking, risk scoring, alerts and document generation.", ["Python", "TypeScript"]),
]

FLAGSHIP = (
    "ProofyX",
    "Multimodal media-forensics platform. Checks images, video, audio and documents with a 7-model ensemble and explains each verdict with Grad-CAM heatmaps, FFT spectra and Error Level Analysis. Inputs are SHA-256 hashed so a result ties to the exact file.",
    ["PyTorch", "FastAPI", "React", "Docker"],
)

TOOLBOX = [
    ("MODELS", ["PyTorch", "TensorFlow", "Hugging Face", "scikit-learn", "OpenCV", "ONNX"]),
    ("SYSTEMS", ["FastAPI", "React", "Vite", "Docker", "Kubernetes", "AWS"]),
    ("DATA", ["PostgreSQL", "MongoDB", "Redis", "Pinecone"]),
    ("LANGUAGES", ["Python", "TypeScript", "JavaScript", "Kotlin", "SQL"]),
]


def slug(name: str) -> str:
    return name.lower().replace(" ", "-")


def defs(width: int, height: int) -> str:
    return f"""<defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#120b09"/><stop offset="1" stop-color="#1a110d"/>
    </linearGradient>
    <radialGradient id="glow" cx="100%" cy="0%" r="90%">
      <stop offset="0" stop-color="{ORANGE}" stop-opacity="0.20"/>
      <stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="{width}" height="{height}" rx="12" fill="url(#bg)"/>
  <rect width="{width}" height="{height}" rx="12" fill="url(#glow)"/>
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


def card(name: str, desc: str, tags: list[str]) -> str:
    w, h = 600, 236
    arrow = f'<path d="M{w - 50} 46 L{w - 30} 26 M{w - 46} 26 H{w - 30} V42" fill="none" stroke="{AMBER}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(name)}">
  <title>{escape(name)}</title>
  {defs(w, h)}
  <rect x="0" y="28" width="3" height="26" fill="{ORANGE}"/>
  <text x="28" y="48" font-family="{SANS}" font-size="22" font-weight="700" fill="#f4efe9" letter-spacing="-0.3">{escape(name)}</text>
  {arrow}
  {lines(desc, 74, 28, 86, 15, 23, "#a79d94")}
  {pills(tags, 28, h - 46)}
</svg>
"""


def flagship(name: str, desc: str, tags: list[str]) -> str:
    w, h = 1220, 200
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(name)} flagship project">
  <title>{escape(name)}</title>
  {defs(w, h)}
  <text x="36" y="46" font-family="{SANS}" font-size="12" font-weight="600" letter-spacing="3.5" fill="{AMBER}">FLAGSHIP PROJECT</text>
  <text x="36" y="84" font-family="{SANS}" font-size="30" font-weight="700" fill="#f4efe9" letter-spacing="-0.5">{escape(name)}</text>
  {lines(desc, 150, 36, 114, 16, 24, "#a79d94")}
  {pills(tags, 36, h - 42)}
</svg>
"""


def toolbox() -> str:
    w, h = 1220, 250
    col_w = (w - 72) // len(TOOLBOX)
    cols = []
    for i, (title, items) in enumerate(TOOLBOX):
        x = 36 + i * col_w
        rows = "\n  ".join(
            f'<text x="{x}" y="{92 + j * 26}" font-family="{SANS}" font-size="15" fill="#d6cfc7">{escape(it)}</text>'
            for j, it in enumerate(items)
        )
        cols.append(
            f'<text x="{x}" y="52" font-family="{SANS}" font-size="12" font-weight="600" letter-spacing="3.5" fill="{AMBER}">{title}</text>\n  {rows}'
        )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Toolbox">
  <title>Toolbox</title>
  {defs(w, h)}
  {chr(10).join("  " + c for c in cols).strip()}
</svg>
"""


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for name, desc, tags in PROJECTS:
        (OUT / f"{slug(name)}.svg").write_text(card(name, desc, tags), encoding="utf-8")
    (OUT / "proofyx.svg").write_text(flagship(*FLAGSHIP), encoding="utf-8")
    (OUT / "toolbox.svg").write_text(toolbox(), encoding="utf-8")


if __name__ == "__main__":
    main()

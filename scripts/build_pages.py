#!/usr/bin/env python3
"""Build the GitHub Pages player (index.html) and a README.md per sample folder.

Run after adding or renaming samples: python3 scripts/build_pages.py
"""
from html import escape
from pathlib import Path

from common import PROMPTS, REFERENCES

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/erikvullings/dutch-tts-samples"
PAGES = "https://erikvullings.github.io/dutch-tts-samples"
ORDER = ["nl-short", "nl-long", "nl-long-normalized", "en-short", "en-long"]

# folder -> (title, anchor, description)
COLLECTIONS = {
    "samples/phonon": ("Phonon 40M Dutch (non-commercial)", "phonon",
        "Gradium Phonon 40M Dutch, Q8 on CPU: `phonon` uses the built-in voice. "
        "Catalogue voices: Ingrid, Eva and Annemiek (female); Thijs, Rutger and Maarten (male). "
        "**Non-commercial comparison only; not covered by the CC BY grant.**"),
    "samples/pocket": ("Pocket TTS", "pocket",
        "Kyutai Pocket TTS via pockettts.cpp (Q8 GGUF, Metal). `pocket-*` clones the Ronnie/Kristin "
        "references, `pocket-female-*` the female references. `pocket-audio8-air-*` and "
        "`pocket-voxcpm2-*` use synthetic Dutch samples from those engines as references. "
        "`pocket-preset-daan` and `pocket-preset-alba` use the official Dutch non-cloning model "
        "on CPU and precomputed embeddings; Alba is English-origin. Whisper heard address errors "
        "in both raw-number long samples; it recognized the number and city in the normalized versions. Streams."),
    "samples/piper": ("Piper", "piper",
        "Piper with espeak-ng. `piper-*`: nl_NL Ronnie (male), en_US Kristin (female). "
        "`piper-female-*`: nl_NL-mls-medium speaker 12500 (id 10), en_US LJ Speech."),
    "samples/audio8": ("Audio8 TTS Preview 0.6B", "audio8",
        "Edge0 Audio8 0.6B, ONNX INT4 on CPU, cloning the Ronnie/Kristin references."),
    "samples/kittentts2": ("KittenTTS 2", "kittentts2",
        "KittenML KittenTTS 2 (MLX). `kitten-*`: DutchWeatherPresenter (nl), Maeve (en). "
        "`kitten-baker-*`: DutchBaker. Powered by KittenML."),
    "samples/omnivoice": ("OmniVoice", "omnivoice",
        "k2-fsa OmniVoice (mlx-community/OmniVoice-bf16), cloning the female references."),
    "samples/lfm3-audio": ("LFM3-Audio-2B (MLX 4-bit)", "lfm3-audio",
        "LiquidAI LFM3-Audio-2B (4-bit MLX via MLX-VLM, revision 221ddc778422af5354d689b450f1a5e21d2b5616), generating Dutch and American English with a female voice."),
    "samples/audio8-realistic-air": ("Audio8 TTS Realistic Air (MLX 8-bit)", "audio8-realistic-air",
        "Edge0 Audio8 TTS Realistic Air, using the community MLX 8-bit selective conversion. Dutch and English, no voice reference."),
    "samples/higgs-tts3": ("Higgs TTS 3 (MLX 6-bit)", "higgs-tts3",
        "Boson AI Higgs TTS 3 using a community MLX 6-bit conversion. Research/non-commercial use only. Built with Higgs TTS 3 licensed from Boson AI USA, Inc."),
    "samples/voxcpm2": ("VoxCPM2 (MLX 4-bit)", "voxcpm2",
        "OpenBMB VoxCPM2, using the MLX 4-bit conversion and natural-language voice design. "
        "The original `voxcpm2` row and five additional female and male designs are synthetic, "
        "not named presets; the labels describe the intended voices. Whisper sometimes heard "
        "'je' for 'uw'; these new designs have not been independently auditioned."),
    "samples/fish-s2-pro": ("Fish Audio S2 Pro (MLX 8-bit)", "fish-s2-pro",
        "Fish Audio S2 Pro using the MLX 8-bit conversion. Research/non-commercial use only. Built with Fish Audio."),
    "samples/supertonic3": ("Supertonic 3", "supertonic3",
        "Supertone Supertonic 3 (ONNX Runtime), using preset voice F1 for Dutch and English."),
    "samples/orin": ("Orin TTS (ONNX)", "orin",
        "iForge Technologies Orin TTS, using all ten multilingual presets for Dutch and English. "
        "Orin is derived from Supertonic 3; its upstream licensing notices conflict. "
        "**Not covered by the repository's CC BY grant.** Ryan's Dutch samples exceed full-scale "
        "amplitude and may clip during playback. Elena has an unusually bright high-frequency profile "
        "according to the model card. These samples have not been independently auditioned."),
    "samples/zonos3-mini": ("ZONOS3-Mini (hosted)", "zonos3-mini",
        "Zyphra ZONOS3-Mini via the official Hugging Face ZeroGPU Space (keep2_plain decoder, seed 42). "
        "Clones the synthetic female Piper reference. Mini normalizes text automatically: the two Dutch long WAVs "
        "are byte-identical in the initial batch (see the main README for provenance)."),
    "samples/zonos3-small": ("ZONOS3-Small (hosted)", "zonos3-small",
        "Zyphra ZONOS3-Small (61B total, 3.9B active) via the official Hugging Face ZeroGPU Space "
        "(NVFP4 experts, seed 42), cloning the synthetic female Piper reference. "
        "The initial batch contains the Dutch short prompt (see the main README for quota and provenance)."),
    "samples/parkiet": ("Parkiet", "parkiet",
        "pevers/parkiet (Dutch Dia, MPS), cloning the Dutch female reference."),
    "samples/chatterbox": ("Chatterbox Multilingual V3", "chatterbox",
        "Resemble AI Chatterbox Multilingual V3 (MPS), cloning the female references. "
        "Outputs carry an inaudible Perth watermark."),
    "samples/kugelaudio": ("KugelAudio-0-Open", "kugelaudio",
        "kugelaudio/kugelaudio-0-open (MIT, PyTorch on CPU), with voices encoded from the female references. "
        "Outputs carry an inaudible AudioSeal watermark."),
    "samples/fish-drama3": ("Fish Audio Drama 3 (Built with Fish Audio)", "fish-drama3",
        "Fish Audio Drama 3 (mlx-community/fish-audio-drama-3-4bit, MLX), cloning the female references. "
        "**Built with Fish Audio.** Fish Audio Community License v1.0: no imitating an identifiable person "
        "without consent, and outputs may not train speech or foundation models. Note the long silent "
        "pauses between sentences in the long prompts (published unedited)."),
    "samples/vibevoice": ("VibeVoice-Realtime-0.5B (research only)", "vibevoice",
        "Microsoft VibeVoice-Realtime-0.5B demo presets `nl-Spk1_woman` and `en-Emma_woman`. "
        "**Research reference only; not covered by the CC BY grant.**"),
    "samples/piper/nl_NL-mls-medium-speakers": ("Piper nl_NL-mls-medium: all 52 speakers", "mls-speakers",
        "Every speaker of `nl_NL-mls-medium` saying nl-short. File name: `mls-<speaker id>-<MLS speaker>.wav`. "
        "Note: this voice handles short sentences poorly. For all 52 speakers the last word ('tien') is "
        "garbled, and about half garble 'Goedemorgen'. Adding a clause ('…, zoals we hadden afgesproken.') "
        "fixed 'half tien' for all speakers in a Whisper check. Likely cause: training on long LibriVox "
        "audiobook clips. Pad short replies or prefer a single-speaker voice such as Ronnie."),
    "references": ("Cloning references", "references",
        "Piper clips used as voice-cloning references (see the main README for how to regenerate them)."),
}


def split(stem):
    """Return (variant, prompt name) for a sample file stem."""
    for name in sorted(PROMPTS, key=len, reverse=True):
        if stem.endswith("-" + name):
            return stem[: -len(name) - 1], name
    if stem.endswith("-reference"):
        lang = stem.rsplit("-", 2)[-2]
        return stem, f"reference ({lang})"
    return stem, ""


def text_for(prompt):
    if prompt in PROMPTS:
        return PROMPTS[prompt]
    if prompt.startswith("reference"):
        return REFERENCES[prompt[-3:-1]]
    return PROMPTS["nl-short"]


def files(folder):
    return sorted((ROOT / folder).glob("*.wav"))


def md_inline(text):
    """Minimal Markdown to HTML for descriptions: `code` and **bold**."""
    out, parts = [], escape(text).split("`")
    for i, part in enumerate(parts):
        if i % 2:
            out.append(f"<code>{part}</code>")
        else:
            bold = part.split("**")
            out.append("".join(f"<strong>{b}</strong>" if j % 2 else b for j, b in enumerate(bold)))
    return "".join(out)


def audio(rel):
    return f'<audio controls preload="none" src="{escape(rel)}"></audio>'


def html_section(folder, title, anchor, desc):
    rows = []
    wavs = files(folder)
    if folder in ("references", "samples/piper/nl_NL-mls-medium-speakers"):
        for f in wavs:
            variant, prompt = split(f.stem)
            rows.append(f"<tr><td><code>{escape(f.name)}</code></td><td>{escape(text_for(prompt))}</td>"
                        f"<td>{audio(f.relative_to(ROOT).as_posix())}</td></tr>")
        head = "<tr><th>File</th><th>Text</th><th>Listen</th></tr>"
    else:
        grid = {}
        for f in wavs:
            variant, prompt = split(f.stem)
            grid.setdefault(variant, {})[prompt] = f
        cols = [p for p in ORDER if any(p in v for v in grid.values())]
        head = "<tr><th>Voice</th>" + "".join(f'<th><abbr title="{escape(PROMPTS[p])}">{p}</abbr></th>' for p in cols) + "</tr>"
        for variant, cells in grid.items():
            tds = "".join(f"<td>{audio(cells[p].relative_to(ROOT).as_posix())}</td>" if p in cells else "<td></td>"
                          for p in cols)
            rows.append(f"<tr><th scope=\"row\"><code>{escape(variant)}</code></th>{tds}</tr>")
    return (f'<section id="{anchor}"><h2>{escape(title)} <a href="#{anchor}">#</a></h2>'
            f"<p>{md_inline(desc)}</p><div class=\"scroll\"><table>{head}{''.join(rows)}</table></div></section>")


def build_html():
    prompts = "".join(f"<tr><th><code>{p}</code></th><td>{escape(PROMPTS[p])}</td></tr>" for p in ORDER)
    toc = "".join(f'<li><a href="#{a}">{escape(t)}</a></li>' for t, a, _ in COLLECTIONS.values())
    sections = "".join(html_section(f, *meta) for f, meta in COLLECTIONS.items())
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Dutch TTS samples</title>
<style>
body {{ font: 16px/1.5 system-ui, sans-serif; max-width: 1200px; margin: 2rem auto; padding: 0 1rem; color: #222; }}
table {{ border-collapse: collapse; margin: .5rem 0 1.5rem; }}
th, td {{ border: 1px solid #ddd; padding: .35rem .5rem; text-align: left; vertical-align: middle; }}
thead th, tr:first-child th {{ background: #f5f5f5; }}
audio {{ width: 220px; height: 36px; }}
.scroll {{ overflow-x: auto; }}
.note {{ background: #fff8e1; border-left: 4px solid #f0b400; padding: .5rem 1rem; }}
h2 a {{ text-decoration: none; color: #bbb; font-size: .8em; }}
@media (prefers-color-scheme: dark) {{
  body {{ background: #111; color: #ddd; }} th, td {{ border-color: #333; }}
  thead th, tr:first-child th {{ background: #1c1c1c; }} .note {{ background: #2a2410; }} a {{ color: #8ab4f8; }}
}}
</style>
</head>
<body>
<h1>Dutch TTS samples</h1>
<p class="note"><strong>All audio is AI-generated.</strong> Some presets are derived from recordings of real speakers. These are listening
samples, not benchmarks. The ZONOS3 samples use official hosted inference; other samples were generated locally. Licences, attribution and setup: see the <a href="{REPO}">repository README</a>.
VibeVoice samples are a research reference only; Phonon samples are a non-commercial comparison.
Orin samples are excluded from the repository's CC BY grant pending clarification of upstream terms.</p>
<h2>Prompts</h2>
<table>{prompts}</table>
<h2>Collections</h2>
<ul>{toc}</ul>
{sections}
<p><small>Generated by <code>scripts/build_pages.py</code>.</small></p>
</body>
</html>
"""


def build_readme(folder, title, anchor, desc):
    lines = [f"# {title}", "", desc, "",
             f"**[▶ Play these samples in your browser]({PAGES}/#{anchor})**", "",
             "GitHub cannot play audio in its file view. Use the player page above, or click a file "
             "below to open it in your browser's built-in player.", "",
             "| File | Text |", "| --- | --- |"]
    for f in files(folder):
        _, prompt = split(f.stem)
        url = f"{PAGES}/{f.relative_to(ROOT).as_posix()}"
        lines.append(f"| [{f.name}]({url}) | {text_for(prompt)} |")
    license_note = ("All audio is AI-generated. Phonon samples are a non-commercial comparison, "
                    "not covered by the repository's CC BY grant. See [SAMPLES-LICENSE.md]"
                    if folder == "samples/phonon" else
                    "All audio is AI-generated. Orin samples are not covered by the repository's "
                    "CC BY grant; upstream terms require clarification. See [SAMPLES-LICENSE.md]"
                    if folder == "samples/orin" else
                    "All audio is AI-generated. See [SAMPLES-LICENSE.md]")
    lines += ["", license_note
              + f"({'../' * len(Path(folder).parts)}SAMPLES-LICENSE.md) for licence and attribution.", ""]
    sample_dir = ROOT / folder
    sample_dir.mkdir(parents=True, exist_ok=True)
    (sample_dir / "README.md").write_text("\n".join(lines))


if __name__ == "__main__":
    (ROOT / "index.html").write_text(build_html())
    for folder, meta in COLLECTIONS.items():
        build_readme(folder, *meta)
    print("wrote index.html and", len(COLLECTIONS), "folder READMEs")

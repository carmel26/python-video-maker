# Manim Intro Animation

A short Manim scene (`VideoMaker`) that transitions a green circle into a blue square, rotates it, morphs into text, spins, and replaces the text.

## Demo

A video demonstration of the rendered scene is attached in this repository.

## Setup

1. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Ensure system dependencies are installed (such as `ffmpeg` and Cairo/Pango libraries; on Debian/Kali ARM64, also see `pkg-config`, `libcairo2-dev`, `libpango1.0-dev`, and `cmake`).

## Render

```bash
manim -pql main.py VideoMaker
```

- `-p`: Preview after rendering
- `-ql`: Low quality (fast draft); use `-qh` for high quality

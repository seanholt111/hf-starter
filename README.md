---
title: Sean Python Starter
emoji: 🛠️
colorFrom: blue
colorTo: green
sdk: gradio
sdk_version: 4.44.0
app_file: app.py
pinned: false
---

# Sean’s Python publishing starter

Tiny Gradio app to prove Hugging Face Spaces works for Sean + Skyler.

## Local test
```bash
pip install -r requirements.txt
python app.py
```

## Deploy on Hugging Face Spaces
1. Sign up at [huggingface.co](https://huggingface.co/join) (GitHub login is fine).
2. **New Space** → SDK **Gradio** → public → create.
3. Upload `app.py` + `requirements.txt` + this `README.md`, **or** link/push this GitHub repo to the Space.
4. Wait for the build → open the Space URL on your phone.

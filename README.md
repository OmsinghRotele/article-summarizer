# ✦ Article Summarizer

An AI-powered article summarizer built with **Hugging Face Transformers** and **Gradio**, using the `facebook/bart-large-cnn` model.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Gradio](https://img.shields.io/badge/Gradio-4.x-orange)
![Transformers](https://img.shields.io/badge/Transformers-4.x-yellow)
![License](https://img.shields.io/badge/License-MIT-green)

---

## Features

- **Paste any long article** and receive a concise summary instantly
- **Interactive Gradio UI** with a dark, editorial aesthetic
- **Adjustable summary length** via `max_length` and `min_length` sliders
- **Live stats** — word count, compression ratio, and inference time
- **Built-in examples** — click to load sample articles

---

## Model

| Property | Value |
|---|---|
| Model | `facebook/bart-large-cnn` |
| Task | Abstractive Summarization |
| Max Input | ~900 tokens (auto-truncated) |
| Device | CPU (change `device=-1` → `device=0` for GPU) |

---

## Quick Start (Local)

# 1. Create a virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
python app.py
```

Visit **http://localhost:7860** in your browser.

---

## Deploy on Hugging Face Spaces

1. Create a new Space at [huggingface.co/spaces](https://huggingface.co/spaces)
2. Choose **Gradio** as the SDK
3. Upload `app.py` and `requirements.txt`  
   *or* connect your GitHub repo via the **Repository** tab
4. The Space builds automatically — your live URL will be:  
   `https://huggingface.co/spaces/<username>/article-summarizer`

---

## Deploy on Streamlit Cloud *(alternative)*

> Streamlit Cloud doesn't natively run Gradio, but you can wrap the logic in a lightweight Streamlit front-end using `st.text_area`, `st.slider`, and `st.button`.

---

## Experimenting with Summary Length

| Slider | Effect |
|---|---|
| **Max Length** (50–500) | Hard upper bound on generated tokens. Increase for richer, longer summaries. |
| **Min Length** (10–200) | Prevents the model from outputting a single sentence. |

**Tip:** For a one-sentence TL;DR set `min=10, max=60`. For a full paragraph set `min=60, max=300`.

---

## Project Structure

```
article-summarizer/
├── app.py           # Gradio application
├── requirements.txt # Python dependencies
└── README.md        # This file
```

---

## License

MIT — free to use, modify, and deploy.

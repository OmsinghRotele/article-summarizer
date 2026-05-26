# 📰 Article Summarizer

> An AI-powered article summarizer built with **Hugging Face Transformers** and **Gradio**, using the `facebook/bart-large-cnn` model.

[![Python](https://img.shields.io/badge/Python-3.10-blue?logo=python)](https://www.python.org/)
[![Gradio](https://img.shields.io/badge/Gradio-4.44.0-orange?logo=gradio)](https://gradio.app/)
[![Transformers](https://img.shields.io/badge/Transformers-4.44.0-yellow?logo=huggingface)](https://huggingface.co/transformers/)
[![Model](https://img.shields.io/badge/Model-BART--large--CNN-purple)](https://huggingface.co/facebook/bart-large-cnn)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![HF Spaces](https://img.shields.io/badge/🤗%20Live%20Demo-HF%20Spaces-blue)](https://huggingface.co/spaces/OmsinghRotele/article-summarizer)

---

## 🚀 Live Demo

👉 **[Try it on Hugging Face Spaces](https://huggingface.co/spaces/OmsinghRotele/article-summarizer)**

---

## 📌 About

This project is an AI-powered **Article Summarizer** web app built with Hugging Face Transformers and Gradio. Paste any long-form article and get a concise, human-readable summary in seconds using Facebook's BART model fine-tuned on CNN/DailyMail news data.

---

## ✨ Features

- 📄 Accepts any long article as input — news, blogs, research, essays
- 🤖 Generates abstractive summaries using `facebook/bart-large-cnn`
- 🎛️ Adjustable `max_length` and `min_length` sliders to control summary size
- 📊 Shows word count, compression %, and inference time
- 💡 Built-in example articles to try instantly
- ✂️ Auto-truncates articles exceeding 900 tokens

---

## 🧠 Model Details

| Property | Value |
|---|---|
| Model | [`facebook/bart-large-cnn`](https://huggingface.co/facebook/bart-large-cnn) |
| Task | Abstractive Text Summarization |
| Architecture | BART (Bidirectional and Auto-Regressive Transformer) |
| Fine-tuned on | CNN / DailyMail dataset |
| Max Input | ~900 tokens (auto-truncated if exceeded) |
| Device | CPU |

---

## 🎛️ Summary Length Controls

| Slider | Range | Effect |
|---|---|---|
| **Max Length** | 50 – 500 tokens | Upper bound on output length |
| **Min Length** | 10 – 200 tokens | Prevents trivially short output |

| Preset | min | max |
|---|---|---|
| One-sentence TL;DR | 10 | 60 |
| Short paragraph *(default)* | 40 | 130 |
| Detailed summary | 60 | 300 |

---

## 🗂️ Project Structure

```
article-summarizer/
├── app.py            # Gradio app (main entry point)
├── requirements.txt  # Python dependencies
└── README.md         # This file
```

---

## ⚙️ Local Setup

```bash
# 1. Clone the repository
git clone https://github.com/OmsinghRotele/article-summarizer.git
cd article-summarizer

# 2. Create a virtual environment
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python app.py
```

Open **http://localhost:7860** in your browser.

---

## 📦 Dependencies

```
gradio==4.44.0
transformers==4.44.0
torch>=2.2.0
huggingface_hub==0.24.7
sentencepiece==0.2.0
numpy<2
starlette==0.37.2
jinja2==3.0.3
```

---

## ☁️ Deployment

Deployed on **Hugging Face Spaces** using the Gradio SDK.

| | Link |
|---|---|
| 🤗 Hugging Face Spaces | [OmsinghRotele/article-summarizer](https://huggingface.co/spaces/OmsinghRotele/article-summarizer) |
| 💻 GitHub | [OmsinghRotele/article-summarizer](https://github.com/OmsinghRotele/article-summarizer) |

---

## 📄 License

MIT — free to use, modify, and deploy.

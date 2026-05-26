import gradio as gr
from transformers import pipeline
import time

print("Loading summarization model …")
summarizer = pipeline(
    "summarization",
    model="facebook/bart-large-cnn",
    device=-1,
)
print("Model ready.")


def summarize_article(article: str, max_length: int, min_length: int) -> str:
    article = article.strip()
    if not article:
        return "⚠️ Please paste an article first."
    word_count = len(article.split())
    if word_count < 30:
        return "⚠️ Article is too short (need at least 30 words)."
    if min_length >= max_length:
        return "⚠️ Min length must be less than Max length."
    tokens = article.split()
    if len(tokens) > 900:
        article = " ".join(tokens[:900])
    start = time.time()
    result = summarizer(article, max_length=max_length, min_length=min_length, do_sample=False)
    elapsed = time.time() - start
    summary = result[0]["summary_text"]
    summary_words = len(summary.split())
    compression = round((1 - summary_words / word_count) * 100, 1)
    return (
        f"{summary}\n\n---\n"
        f"Original: {word_count} words | Summary: {summary_words} words | "
        f"Compression: {compression}% | Time: {elapsed:.1f}s"
    )


EXAMPLES = [
    [
        "Artificial intelligence is rapidly transforming industries across the globe, "
        "from healthcare to finance, education to transportation. Machine learning algorithms "
        "can now diagnose diseases from medical images with accuracy rivalling expert physicians, "
        "predict stock-market movements by analysing vast datasets, personalise educational "
        "content for individual students, and power self-driving vehicles. Recent breakthroughs — "
        "particularly the development of large language models such as GPT and BERT — have "
        "demonstrated unprecedented capabilities in understanding and generating human language. "
        "However, these advances also raise important ethical questions about privacy, bias, "
        "job displacement, and the concentration of power in a small number of tech companies. "
        "Researchers and policy-makers are debating how to govern AI to ensure its benefits "
        "are widely shared while mitigating potential harms.",
        130, 40,
    ],
    [
        "Climate change is one of the most significant challenges facing humanity. "
        "The Earth's average temperature has risen by approximately 1.1 degrees Celsius "
        "since pre-industrial times due to burning of fossil fuels and deforestation. "
        "This warming is causing disruption to natural systems including melting ice caps, "
        "rising sea levels, and more frequent extreme weather events such as hurricanes, "
        "droughts, and wildfires. The IPCC is clear: without dramatic reductions in "
        "greenhouse-gas emissions the world faces catastrophic consequences by end of century. "
        "Transitioning to renewable energy, improving efficiency, and protecting forests "
        "are all crucial steps. Many countries have committed to net-zero by 2050 but "
        "experts warn current policies fall far short of what is needed.",
        120, 40,
    ],
]

demo = gr.Interface(
    fn=summarize_article,
    inputs=[
        gr.Textbox(lines=12, label="Article Text",
                   placeholder="Paste a news article or any long-form text here…"),
        gr.Slider(50, 500, value=130, step=10, label="Max Summary Length (tokens)"),
        gr.Slider(10, 200, value=40,  step=5,  label="Min Summary Length (tokens)"),
    ],
    outputs=gr.Textbox(lines=8, label="Summary"),
    title="Article Summarizer",
    description="Summarize any article using facebook/bart-large-cnn. Adjust the sliders to control summary length.",
    examples=EXAMPLES,
    cache_examples=False,
    allow_flagging="never",
)

demo.launch(server_name="0.0.0.0", server_port=7860)

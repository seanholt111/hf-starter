"""Tiny Gradio starter — proves Python hosting on Hugging Face Spaces."""
import gradio as gr


def greet(name: str, vibe: str) -> str:
    name = (name or "friend").strip()
    return f"Hey {name} — Skyler can ship real Python apps to you now. Vibe: {vibe}."


demo = gr.Interface(
    fn=greet,
    inputs=[
        gr.Textbox(label="Your name", placeholder="Sean"),
        gr.Radio(["chill", "builder", "chaos"], label="Mode", value="builder"),
    ],
    outputs=gr.Textbox(label="Reply"),
    title="Sean’s Python publishing starter",
    description="If you can open this link, Hugging Face Spaces is working. Next apps can be calculators, simulations, file tools, etc.",
    examples=[["Sean", "builder"], ["Brother-in-law", "chill"]],
)

if __name__ == "__main__":
    demo.launch()

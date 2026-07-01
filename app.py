import gradio as gr
from ultralytics import YOLO
from PIL import Image

model = YOLO("best.pt")

def detect_food(image, confidence):
    results = model.predict(image, conf=confidence)
    annotated = results[0].plot()
    output_image = Image.fromarray(annotated[..., ::-1])

    seen = {}
    for box in results[0].boxes:
        class_id = int(box.cls[0])
        food_name = model.names[class_id].replace("_", " ").title()
        seen[food_name] = seen.get(food_name, 0) + 1

    if not seen:
        return output_image, "❌ No food detected — try lowering the confidence threshold.", None

    summary_lines = [f"- {name} × {count}" for name, count in seen.items()]
    summary = "🍽️ **Detected Items:**\n\n" + "\n".join(summary_lines)

    save_path = "detected_output.png"
    output_image.save(save_path)

    return output_image, summary, save_path

theme_toggle_js = """
() => {
    document.body.classList.toggle('dark');
}
"""

with gr.Blocks(theme=gr.themes.Soft(), title="NutriVision", css="footer {visibility: hidden}") as demo:
    with gr.Row():
        gr.Markdown("# 🍱 NutriVision — Food Detection")
        theme_btn = gr.Button("🌓 Toggle Theme", size="sm", scale=0)

    gr.Markdown("Upload a food image to detect items using a custom-trained **YOLOv11** model.")

    with gr.Row():
        with gr.Column():
            image_input = gr.Image(type="pil", label="Upload Food Image")
            confidence = gr.Slider(
                minimum=0.1, maximum=0.9, value=0.35, step=0.05,
                label="🎚️ Detection Confidence Threshold",
                info="Lower = detects more items (less strict) · Higher = only confident detections"
            )
            submit_btn = gr.Button("Analyze 🔍", variant="primary")
        with gr.Column():
            image_output = gr.Image(type="pil", label="Detected Items")
            summary_output = gr.Markdown()
            download_output = gr.File(label="⬇️ Download Annotated Image")

    submit_btn.click(
        fn=detect_food,
        inputs=[image_input, confidence],
        outputs=[image_output, summary_output, download_output]
    )

    theme_btn.click(fn=None, js=theme_toggle_js)

    gr.HTML("""
        <div style="text-align:center; font-size:13px; color:#888; margin-top:8px;">
            Built by Diwash Adhikari
            &nbsp;·&nbsp;
            <a href="https://gradio.app" target="_blank">Built with Gradio</a>
        </div>
    """)

demo.launch(share=True, debug=True)

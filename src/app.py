"""
app.py — Gradio 3-tab UI for MobileVLM Plant Disease Advisor.

Tabs:
    1. English Diagnosis  — image + text question → English answer
    2. Hindi Voice        — image + Hindi audio → Hindi advisory + audio
    3. Paper Replication  — image + question → base model answer (LoRA disabled)

Run on Kaggle:
    python src/app.py
    # or in a notebook cell: exec(open('src/app.py').read())
"""

import os
import gradio as gr
import whisper
from gtts import gTTS

from src.inference import load_model, vlm_answer
from src.hindi_pipeline import run_hindi_pipeline

# ── Paths ──────────────────────────────────────────────────────────────────────
PV_ROOT = "/kaggle/input/datasets/abdallahalidev/plantvillage-dataset/color"

# ── Load models once ───────────────────────────────────────────────────────────
model, tokenizer, image_processor = load_model()
whisper_model = whisper.load_model("small")

# ── Example images ─────────────────────────────────────────────────────────────
EXAMPLE_CLASSES = [
    "Potato___Early_blight", "Tomato___Late_blight",
    "Squash___Powdery_mildew", "Apple___Apple_scab", "Strawberry___healthy"
]
example_plant_paths = []
for cls in EXAMPLE_CLASSES:
    d = os.path.join(PV_ROOT, cls)
    if os.path.isdir(d):
        files = sorted(os.listdir(d))
        if files:
            example_plant_paths.append(os.path.join(d, files[0]))

hindi_audio_path = '/kaggle/working/test_hindi.mp3'

# ── CSS ────────────────────────────────────────────────────────────────────────
css = """
.gradio-container { font-family: 'Inter','Segoe UI',sans-serif !important; max-width: 1200px !important; }
.gr-button-primary { background: linear-gradient(135deg,#2d8659 0%,#4caf50 100%) !important; border: none !important; font-weight: 600 !important; }
.hero { background: linear-gradient(135deg,#1b5e20 0%,#2e7d32 50%,#43a047 100%); color: white; padding: 36px 28px; border-radius: 14px; text-align: center; margin-bottom: 24px; }
.hero h1 { font-size: 34px; margin: 0 0 10px 0; color: white !important; font-weight: 700; }
.hero p  { font-size: 17px; margin: 0; opacity: 0.95; color: white !important; }
.footer  { text-align: center; margin-top: 32px; padding: 20px; color: #666; font-size: 13px; border-top: 1px solid #eee; }
.footer strong { color: #2e7d32; }
"""

# ── Tab functions ──────────────────────────────────────────────────────────────
def tab1_english(image, question):
    if image is None:
        return "⚠️ Please upload a plant image."
    if not question or not question.strip():
        question = "What disease does this plant have?"
    return vlm_answer(image, question, model, tokenizer, image_processor, use_lora=True)


def tab2_hindi(image, audio_path):
    if image is None:
        return "⚠️ Please upload a plant image.", "", None
    if audio_path is None:
        return "⚠️ Please provide a Hindi audio clip.", "", None

    en_diag, hi_adv, out_audio = run_hindi_pipeline(
        image=image,
        audio_path=audio_path,
        model=model,
        tokenizer=tokenizer,
        image_processor=image_processor,
        whisper_model=whisper_model,
        output_audio_path='/kaggle/working/gradio_advisory.mp3',
    )
    trace = f"Diagnosis (EN): {en_diag}\nHindi Advisory: {hi_adv[:80]}..."
    return trace, hi_adv, out_audio


def tab3_base(image, question):
    if image is None:
        return "⚠️ Please upload an image."
    if not question or not question.strip():
        question = "Describe what you see in this image."
    return vlm_answer(image, question, model, tokenizer, image_processor,
                      use_lora=False, max_new_tokens=200)


# ── Gradio UI ──────────────────────────────────────────────────────────────────
try:
    app.close()        # type: ignore
except Exception:
    pass
try:
    gr.close_all()
except Exception:
    pass

with gr.Blocks(
    theme=gr.themes.Soft(primary_hue="green", secondary_hue="emerald"),
    css=css,
    title="Plant Disease AI"
) as app:

    gr.HTML('<div class="hero"><h1>🌱 Plant Disease AI — Hindi Voice Advisor</h1>'
            '<p>MobileVLM V2 + LoRA fine-tuning + Hindi voice pipeline</p></div>')

    with gr.Tabs():

        # Tab 1 — English Diagnosis
        with gr.Tab("🔬 English Diagnosis"):
            with gr.Row():
                with gr.Column():
                    img1 = gr.Image(type="pil", label="Plant Image", height=300)
                    q1   = gr.Textbox(label="Question",
                                      value="What disease does this plant have?")
                    btn1 = gr.Button("Diagnose", variant="primary", size="lg")
                with gr.Column():
                    out1 = gr.Textbox(label="Diagnosis", lines=8, show_copy_button=True)
            if example_plant_paths:
                gr.Examples(
                    examples=[[p, "What disease does this plant have?"]
                               for p in example_plant_paths],
                    inputs=[img1, q1]
                )
            btn1.click(tab1_english, [img1, q1], out1)

        # Tab 2 — Hindi Voice Pipeline
        with gr.Tab("🎙️ Hindi Voice"):
            with gr.Row():
                with gr.Column():
                    img2      = gr.Image(type="pil", label="Plant Image", height=280)
                    audio_in  = gr.Audio(sources=["microphone", "upload"],
                                         type="filepath", label="Hindi Audio")
                    btn2      = gr.Button("Run Full Pipeline", variant="primary", size="lg")
                with gr.Column():
                    log2      = gr.Textbox(label="Pipeline Trace", lines=3)
                    hi_out    = gr.Textbox(label="Hindi Advisory", lines=7,
                                           show_copy_button=True)
                    audio_out = gr.Audio(label="Hindi Audio Output", type="filepath")
            if os.path.exists(hindi_audio_path) and example_plant_paths:
                gr.Examples(
                    examples=[[example_plant_paths[i], hindi_audio_path]
                               for i in range(min(3, len(example_plant_paths)))],
                    inputs=[img2, audio_in]
                )
            btn2.click(tab2_hindi, [img2, audio_in], [log2, hi_out, audio_out])

        # Tab 3 — Paper Replication (base model, no LoRA)
        with gr.Tab("📚 Paper Replication"):
            with gr.Row():
                with gr.Column():
                    img3 = gr.Image(type="pil", label="Any Image", height=300)
                    q3   = gr.Textbox(label="Question",
                                      value="Describe what you see in this image.")
                    btn3 = gr.Button("Run Base Model", variant="primary", size="lg")
                with gr.Column():
                    out3 = gr.Textbox(label="Base Model Output", lines=10,
                                      show_copy_button=True)
            btn3.click(tab3_base, [img3, q3], out3)

    gr.HTML(
        '<div class="footer">'
        '<strong>MobileVLM V2-1.7B</strong> (Chu et al., 2024) · '
        '<strong>LoRA r=128</strong> (Hu et al., 2022) · '
        '<strong>PlantVillage</strong> (Mohanty et al., 2016)<br>'
        'Kaggle T4 · 1h 47m training · fp32 · 38 classes · 80% accuracy'
        '</div>'
    )

if __name__ == "__main__":
    app.launch(share=True, debug=False, show_error=True)

# MobileVLM Plant Disease Advisor — Hindi Voice Pipeline

> Fine-tuned MobileVLM V2 on PlantVillage with LoRA + Hindi voice pipeline for Indian farmers

[![Model](https://img.shields.io/badge/HuggingFace-MobileVLM_V2_1.7B-yellow)](https://huggingface.co/mtgv/MobileVLM_V2-1.7B)
[![Dataset](https://img.shields.io/badge/Dataset-PlantVillage_38_classes-green)](https://www.kaggle.com/datasets/abdallahalidev/plantvillage-dataset)
[![Adapter](https://img.shields.io/badge/LoRA_Adapter-247MB-blue)](https://www.kaggle.com/code/bhavikamulani/mobilevlm-path-b-fp32)
[![Accuracy](https://img.shields.io/badge/Accuracy-80%25-brightgreen)]()

---

## What This Project Does

Indian farmers need real-time plant disease diagnosis — but existing tools are English-only, cloud-dependent, and designed for high-end devices. This project addresses that gap:

1. **Farmer speaks Hindi** → Whisper STT transcribes + translates to English
2. **Model sees the plant image** → LoRA fine-tuned MobileVLM V2 diagnoses the disease
3. **Advisory delivered in Hindi** → gTTS reads the treatment back to the farmer

---

## Architecture

```
Image (336×336)
      ↓
CLIP ViT-L/14 Vision Encoder     ← 576 visual tokens
      ↓
LDP Projector (key innovation)   ← 576 → 144 tokens (75% reduction)
      ↓
MobileLLaMA 1.4B + LoRA Adapter  ← r=128, alpha=256
      ↓
English Diagnosis
      ↓
KB_HINDI Lookup (38 entries)
      ↓
gTTS → Hindi Audio Output
```

**Three components of MobileVLM:**
| Component | Detail |
|---|---|
| Visual Encoder | CLIP ViT-L/14 @ 336×336 → 576 tokens |
| LDP Projector | Depthwise + Pointwise Conv → 144 tokens |
| MobileLLaMA | 1.4B params, 24 layers, hidden dim 2048 |

---

## Training Details

| Parameter | Value |
|---|---|
| Base Model | MobileVLM V2-1.7B |
| Dataset | PlantVillage (38 classes, ~54K images) |
| Fine-tuning Method | LoRA (PEFT) |
| LoRA Rank (r) | 128 |
| LoRA Alpha | 256 |
| LoRA Dropout | 0.05 |
| Target Modules | q_proj, k_proj, v_proj, o_proj |
| Precision | fp32 (fp16 caused NaN cascade) |
| Epochs | 2 |
| Steps | 6,080 |
| Training Time | 1h 47m on Kaggle T4 GPU |
| Final Loss | 0.003 (mean 0.0794) |
| Accuracy | 80% on held-out test set (8/10) |

---

## Repository Structure

```
mobilevlm-plant-disease/
│
├── README.md
│
├── notebooks/
│   ├── 01_training.ipynb          ← LoRA fine-tuning on PlantVillage
│   └── 02_hindi_voice_demo.ipynb  ← Full inference + Hindi pipeline
│
├── src/
│   ├── inference.py               ← Core vlm_answer() function
│   ├── hindi_pipeline.py          ← Whisper + KB_HINDI + gTTS pipeline
│   ├── knowledge_base.py          ← KB_HINDI — 38 Hindi advisories
│   └── app.py                     ← Gradio UI (3-tab interface)
│
├── scripts/
│   └── bootstrap.sh               ← One-shot environment setup
│
└── assets/
    └── architecture.png           ← Architecture diagram
```

---

## Quick Start (Kaggle)

### Step 1 — Add datasets to your Kaggle notebook:
- `abdallahalidev/plantvillage-dataset`
- `https://www.kaggle.com/code/bhavikamulani/mobilevlm-path-b-fp32`

### Step 2 — Run bootstrap:
```python
import subprocess, sys
subprocess.run([sys.executable, "-m", "pip", "install",
    "--force-reinstall", "--no-deps", "--quiet",
    "transformers==4.37.2", "tokenizers==0.15.2",
    "huggingface_hub==0.20.3", "peft==0.7.1", "accelerate==0.25.0"])
subprocess.run([sys.executable, "-m", "pip", "install", "--quiet",
    "openai-whisper", "gTTS", "deep-translator", "soundfile",
    "gradio==4.44.1"])
```

### Step 3 — Run inference:
```python
from src.inference import load_model, vlm_answer
from PIL import Image

model, tokenizer, image_processor = load_model()
img = Image.open("your_plant.jpg")
result = vlm_answer(img, "What disease does this plant have?", model, tokenizer, image_processor)
print(result)
```

---

## Hindi Voice Pipeline

```python
from src.hindi_pipeline import run_hindi_pipeline

# audio_path = path to farmer's Hindi voice recording
diagnosis, hindi_advisory, audio_output = run_hindi_pipeline(
    image=img,
    audio_path="farmer_question.mp3"
)
# Returns: English diagnosis, Hindi advisory text, Hindi .mp3 file
```

---

## Supported Plant Classes (38)

| Crop | Diseases |
|---|---|
| Apple | Apple scab, Black rot, Cedar apple rust, Healthy |
| Cherry | Powdery mildew, Healthy |
| Corn | Gray leaf spot, Common rust, Northern leaf blight, Healthy |
| Grape | Black rot, Esca, Leaf blight, Healthy |
| Orange | Citrus greening (Huanglongbing) |
| Peach | Bacterial spot, Healthy |
| Bell Pepper | Bacterial spot, Healthy |
| Potato | Early blight, Late blight, Healthy |
| Raspberry | Healthy |
| Soybean | Healthy |
| Squash | Powdery mildew |
| Strawberry | Leaf scorch, Healthy |
| Tomato | Bacterial spot, Early blight, Late blight, Leaf mold, Septoria leaf spot, Spider mites, Target spot, Yellow leaf curl virus, Mosaic virus, Healthy |

---

## Known Limitations

- 38 PlantVillage classes only — does not cover rice, wheat, cotton, sugarcane, mango
- Trained on studio images — real field photos may reduce accuracy
- Evaluation set: 10 images (small — 80% = 8/10 correct)
- No OOD detection — model force-fits any image to a known class
- gTTS requires internet connection — not fully offline

---

## Tech Stack

| Tool | Version | Role |
|---|---|---|
| PyTorch | latest | Core deep learning engine |
| transformers | 4.37.2 | Model loading + tokenization |
| peft | 0.7.1 | LoRA adapter management |
| huggingface_hub | 0.20.3 | Model download |
| openai-whisper | latest (small) | Hindi STT + translation |
| gTTS | latest | Hindi text-to-speech |
| gradio | 4.44.1 | Web UI |
| accelerate | 0.25.0 | Training acceleration |

---

## References

1. Chu et al. (2024) — [MobileVLM: A Fast, Strong and Open VLM for Mobile Devices](https://arxiv.org/abs/2312.16886)
2. Hu et al. (2022) — [LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/abs/2106.09685)
3. Mohanty et al. (2016) — [PlantVillage Dataset](https://arxiv.org/abs/1604.03169)
4. Radford et al. (2021) — [CLIP: Learning Transferable Visual Models](https://arxiv.org/abs/2103.00020)
5. Radford et al. (2022) — [Whisper: Robust Speech Recognition](https://arxiv.org/abs/2212.04356)

---

## Author

**Bhavika Mulani** | MScIT | Dhirubhai Ambani University  
Academic Representative, MScIT Batch 2025-27  
LoRA Adapter: [Kaggle Dataset](https://www.kaggle.com/code/bhavikamulani/mobilevlm-path-b-fp32)
Hindi Voice Demo: [Kaggle Dataset](https://www.kaggle.com/code/bhavikamulani/mobilevlm-hindi-voice-demo)
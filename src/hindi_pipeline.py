"""
hindi_pipeline.py — Full Hindi voice advisory pipeline.

Flow:
    Hindi audio (mp3/wav)
        ↓ Whisper STT (task=translate → English)
    English question
        ↓ MobileVLM inference
    English diagnosis
        ↓ match_prediction_to_class()
    PlantVillage class key
        ↓ KB_HINDI lookup
    Hindi advisory text
        ↓ gTTS
    Hindi audio output (.mp3)
"""

import whisper
from gtts import gTTS
from src.knowledge_base import KB_HINDI
from src.inference import vlm_answer

# ── Keyword maps for matching VLM output to class keys ────────────────────────
CROP_KEYWORDS = {
    "apple": "Apple",
    "blueberry": "Blueberry",
    "cherry": "Cherry_(including_sour)",
    "corn": "Corn_(maize)",
    "maize": "Corn_(maize)",
    "grape": "Grape",
    "orange": "Orange",
    "peach": "Peach",
    "pepper": "Pepper,_bell",
    "bell pepper": "Pepper,_bell",
    "potato": "Potato",
    "raspberry": "Raspberry",
    "soybean": "Soybean",
    "squash": "Squash",
    "strawberry": "Strawberry",
    "tomato": "Tomato",
}

DISEASE_KEYWORDS = {
    "scab": "Apple_scab",
    "black rot": "Black_rot",
    "cedar": "Cedar_apple_rust",
    "rust": "Common_rust_",
    "powdery mildew": "Powdery_mildew",
    "gray leaf spot": "Cercospora_leaf_spot Gray_leaf_spot",
    "grey leaf spot": "Cercospora_leaf_spot Gray_leaf_spot",
    "northern leaf blight": "Northern_Leaf_Blight",
    "esca": "Esca_(Black_Measles)",
    "measles": "Esca_(Black_Measles)",
    "leaf blight": "Leaf_blight_(Isariopsis_Leaf_Spot)",
    "greening": "Haunglongbing_(Citrus_greening)",
    "huanglongbing": "Haunglongbing_(Citrus_greening)",
    "bacterial spot": "Bacterial_spot",
    "early blight": "Early_blight",
    "late blight": "Late_blight",
    "leaf mold": "Leaf_Mold",
    "septoria": "Septoria_leaf_spot",
    "spider mite": "Spider_mites Two-spotted_spider_mite",
    "target spot": "Target_Spot",
    "yellow leaf curl": "Tomato_Yellow_Leaf_Curl_Virus",
    "mosaic": "Tomato_mosaic_virus",
    "leaf scorch": "Leaf_scorch",
    "healthy": "healthy",
}


def match_prediction_to_class(english_diagnosis: str) -> str:
    """
    Map a free-text English diagnosis to one of the 38 PlantVillage class keys.

    Args:
        english_diagnosis — raw string from vlm_answer()

    Returns:
        str — matched class key, or 'Tomato___healthy' as fallback
    """
    text = english_diagnosis.lower()

    crop_match = None
    for keyword, crop_prefix in CROP_KEYWORDS.items():
        if keyword in text:
            crop_match = crop_prefix
            break

    disease_match = "healthy"
    for keyword, disease_suffix in DISEASE_KEYWORDS.items():
        if keyword in text:
            disease_match = disease_suffix
            break

    if crop_match:
        candidate = f"{crop_match}___{disease_match}"
        if candidate in KB_HINDI:
            return candidate

    # Fallback: search KB directly
    for key in KB_HINDI:
        if disease_match.lower() in key.lower():
            return key

    return "Tomato___healthy"  # safe fallback


def compose_advisory(class_key: str) -> str:
    """
    Build a Hindi advisory string from the KB_HINDI knowledge base.

    Args:
        class_key — one of the 38 PlantVillage class keys

    Returns:
        str — full Hindi advisory text
    """
    entry = KB_HINDI.get(class_key, KB_HINDI["Tomato___healthy"])
    crop     = entry["crop"]
    disease  = entry["disease"]
    symptoms = entry["symptoms"]
    treatment = entry["treatment"]

    advisory = (
        f"नमस्ते किसान भाई। "
        f"आपके {crop} के पौधे की जाँच के बाद पता चला है कि "
        f"इसमें {disease} है। "
        f"लक्षण: {symptoms} "
        f"उपचार: {treatment}"
    )
    return advisory


def run_hindi_pipeline(image, audio_path: str,
                       model, tokenizer, image_processor,
                       output_audio_path: str = '/kaggle/working/advisory_output.mp3',
                       whisper_model=None):
    """
    Full end-to-end Hindi voice advisory pipeline.

    Args:
        image             — PIL.Image of the plant
        audio_path        — path to the farmer's Hindi audio file
        model             — loaded PeftModel
        tokenizer         — LlamaTokenizer
        image_processor   — CLIP processor
        output_audio_path — where to save the Hindi .mp3 output
        whisper_model     — optional pre-loaded Whisper model (loads 'small' if None)

    Returns:
        tuple: (english_diagnosis, hindi_advisory_text, output_audio_path)
    """
    # Load Whisper if not provided
    if whisper_model is None:
        whisper_model = whisper.load_model("small")

    # Step 1: Hindi audio → English text
    result = whisper_model.transcribe(audio_path, language='hi', task='translate')
    english_question = result['text'].strip()
    print(f"Whisper output: {english_question}")

    # Step 2: Image + English question → English diagnosis
    english_diagnosis = vlm_answer(
        image, "What disease does this plant have?",
        model, tokenizer, image_processor, use_lora=True
    )
    print(f"VLM diagnosis: {english_diagnosis}")

    # Step 3: Map diagnosis to class key
    class_key = match_prediction_to_class(english_diagnosis)
    print(f"Matched class: {class_key}")

    # Step 4: Build Hindi advisory
    hindi_advisory = compose_advisory(class_key)
    print(f"Hindi advisory: {hindi_advisory[:80]}...")

    # Step 5: Hindi text → Hindi audio
    gTTS(text=hindi_advisory, lang='hi').save(output_audio_path)
    print(f"✓ Hindi audio saved to {output_audio_path}")

    return english_diagnosis, hindi_advisory, output_audio_path

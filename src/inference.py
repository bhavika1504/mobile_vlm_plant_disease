"""
inference.py — Core MobileVLM inference functions.

Loads base model + LoRA adapter and runs VQA inference on plant images.
Tested on Kaggle T4 GPU with fp32 precision.
"""

import os
import sys
import torch
from PIL import Image

# Add MobileVLM repo to path (must be cloned first)
sys.path.insert(0, '/kaggle/working/MobileVLM')

from transformers import LlamaTokenizer
from peft import PeftModel
from mobilevlm.model.mobilellama import MobileLlamaForCausalLM
from mobilevlm.conversation import conv_templates, SeparatorStyle
from mobilevlm.utils import process_images, tokenizer_image_token, KeywordsStoppingCriteria
from mobilevlm.constants import IMAGE_TOKEN_INDEX, DEFAULT_IMAGE_TOKEN

# ── Default paths (override if needed) ────────────────────────────────────────
BASE_PATH    = "/kaggle/working/MobileVLM/checkpoints/MobileVLM_V2-1.7B"
ADAPTER_PATH = "/kaggle/input/datasets/bhavikamulani/mobilevlm-plant-disease-lora-adapter"


def load_model(base_path=BASE_PATH, adapter_path=ADAPTER_PATH):
    """
    Load base MobileVLM V2-1.7B + LoRA adapter onto CUDA.

    Returns:
        model         — PeftModel on CUDA, eval mode
        tokenizer     — LlamaTokenizer
        image_processor — CLIP image preprocessor
    """
    print("Loading tokenizer...")
    tokenizer = LlamaTokenizer.from_pretrained(base_path, use_fast=False)

    print("Loading base model (fp16 for memory)...")
    model = MobileLlamaForCausalLM.from_pretrained(base_path, torch_dtype=torch.float16)

    print("Loading vision tower...")
    vt = model.get_vision_tower()
    vt.load_model()
    vt.to('cuda', torch.float16)
    image_processor = vt.image_processor

    print("Applying LoRA adapter...")
    model = PeftModel.from_pretrained(model, adapter_path)

    # Load non-LoRA trainables (e.g. projector weights trained outside LoRA)
    non_lora_path = os.path.join(adapter_path, 'non_lora_trainables.bin')
    non_lora = torch.load(non_lora_path, map_location='cpu')
    model.load_state_dict(non_lora, strict=False)

    model.cuda().eval()
    print("✓ Model ready\n")

    return model, tokenizer, image_processor


def vlm_answer(pil_image, question, model, tokenizer, image_processor,
               use_lora=True, max_new_tokens=150):
    """
    Run VQA inference on a PIL image with a text question.

    Args:
        pil_image       — PIL.Image object (any mode, converted to RGB internally)
        question        — str, the question to ask about the image
        model           — loaded PeftModel (from load_model())
        tokenizer       — LlamaTokenizer (from load_model())
        image_processor — CLIP processor (from load_model())
        use_lora        — bool, if False disables LoRA adapter (uses base model)
        max_new_tokens  — int, max tokens to generate

    Returns:
        str — model's answer
    """
    images = [pil_image.convert("RGB")]
    images_tensor = process_images(images, image_processor, model.config).to(
        model.device, dtype=torch.float16
    )

    # Build conversation prompt in MobileVLM v1 format
    conv = conv_templates['v1'].copy()
    conv.append_message(conv.roles[0], DEFAULT_IMAGE_TOKEN + "\n" + question)
    conv.append_message(conv.roles[1], None)
    prompt = conv.get_prompt()

    stop_str = conv.sep if conv.sep_style != SeparatorStyle.TWO else conv.sep2
    input_ids = tokenizer_image_token(
        prompt, tokenizer, IMAGE_TOKEN_INDEX, return_tensors="pt"
    ).unsqueeze(0).cuda()
    stopping = KeywordsStoppingCriteria([stop_str], tokenizer, input_ids)

    def _generate():
        with torch.inference_mode():
            return model.generate(
                input_ids=input_ids,
                images=images_tensor,
                do_sample=False,
                max_new_tokens=max_new_tokens,
                use_cache=True,
                stopping_criteria=[stopping],
            )

    # Toggle LoRA adapter on/off
    if use_lora:
        output_ids = _generate()
    else:
        with model.disable_adapter():
            output_ids = _generate()

    # Decode output tokens (skip the input tokens)
    new_tokens = output_ids[0, input_ids.shape[1]:]
    pred = tokenizer.decode(new_tokens, skip_special_tokens=True).strip()
    if pred.endswith(stop_str):
        pred = pred[:-len(stop_str)].strip()

    return pred

#!/bin/bash
# bootstrap.sh — One-shot environment setup for Kaggle T4
# Run this before any notebook cell.

echo "=== Installing pinned ML packages ==="
pip install --force-reinstall --no-deps --quiet \
    transformers==4.37.2 \
    tokenizers==0.15.2 \
    huggingface_hub==0.20.3 \
    peft==0.7.1 \
    accelerate==0.25.0

echo "=== Installing auxiliary packages ==="
pip install --quiet sentencepiece einops scipy

echo "=== Installing voice packages ==="
pip install --quiet openai-whisper gTTS deep-translator soundfile

echo "=== Installing Gradio stack (single transaction) ==="
pip install --quiet \
    gradio==4.44.1 \
    gradio-client==1.3.0 \
    websockets==12.0 \
    click==8.1.7 \
    typer==0.12.5 \
    fastapi==0.115.0 \
    pydantic==2.9.2

echo "=== Cloning MobileVLM repo ==="
cd /kaggle/working
if [ ! -d "MobileVLM" ]; then
    git clone --depth 1 https://github.com/Meituan-AutoML/MobileVLM.git
fi

echo "=== Downloading base model (3.35 GB) ==="
python -c "
from huggingface_hub import snapshot_download
import os
ckpt = '/kaggle/working/MobileVLM/checkpoints/MobileVLM_V2-1.7B/pytorch_model.bin'
os.makedirs('/kaggle/working/MobileVLM/checkpoints/MobileVLM_V2-1.7B', exist_ok=True)
if not os.path.exists(ckpt):
    snapshot_download(
        repo_id='mtgv/MobileVLM_V2-1.7B',
        local_dir='/kaggle/working/MobileVLM/checkpoints/MobileVLM_V2-1.7B',
        local_dir_use_symlinks=False
    )
    print('  Base model downloaded')
else:
    print('  Base model already present')
"

echo ""
echo "============================================"
echo "✓ BOOTSTRAP COMPLETE — ready to run"
echo "============================================"

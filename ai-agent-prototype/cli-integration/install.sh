#!/bin/bash

# Installation script untuk CLI Blackbox Integration

echo "🚀 Menginstal CLI Blackbox Integration..."

# Create virtual environment
python3 -m venv venv

# Activate venv
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Setup configuration
if [ ! -f .env ]; then
    cp .env.example .env
    echo "ℹ️ Silakan edit .env dengan konfigurasi Anda"
fi

echo "✅ Instalasi selesai!"
echo "💫 Untuk memulai: python main.py --help"

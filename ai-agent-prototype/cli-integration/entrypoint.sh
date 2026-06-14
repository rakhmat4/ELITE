#!/bin/bash

# Docker entrypoint untuk Blackbox CLI

set -e

echo "🚀 Starting Mayora AI Agent Blackbox CLI..."

# Ensure .env exists
if [ ! -f .env ]; then
    cp .env.example .env
    echo "⚠️ .env file created. Please configure it."
fi

# Run CLI with arguments
python3 main.py "$@"

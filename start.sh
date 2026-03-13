#!/bin/bash
cd "$(dirname "$0")"

if [ ! -d "venv" ]; then
    echo "Creating venv..."
    python3 -m venv venv
    venv/bin/pip install -r requirements.txt -q
fi

echo "Starting Prompt Forge on http://localhost:7920"
venv/bin/python app.py

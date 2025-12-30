# Product Category Classifier - Frontend

## Overview
Gradio-based web interface for product category classification.

## Installation
```bash
pip install -r requirements.txt
```

## Run Locally
```bash
python app.py
```

The frontend will be available at `http://localhost:7860`

## Configuration
Update `API_URL` in `app.py` to point to your deployed backend API.

## Deployment to Hugging Face

1. Create a new Space on Hugging Face
2. Upload all files
3. Update `API_URL` in `app.py` to your deployed backend URL
4. Set Space SDK to "Gradio"
5. Add `requirements.txt` to the Space

## Features
- Simple text input interface
- Real-time category prediction
- Example inputs for quick testing
- Confidence score display


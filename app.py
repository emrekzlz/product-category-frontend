import gradio as gr
import requests

# Backend API URL (deployment sonrası değiştirilecek)
API_URL = "http://localhost:8000/predict"

def predict_category(description):
    """Frontend'den API'ye istek gönder"""
    if not description.strip():
        return "Please enter a product description!"
    
    try:
        response = requests.post(
            API_URL,
            json={"description": description},
            timeout=10
        )
        response.raise_for_status()
        result = response.json()
        
        return f"""
        **Product Description:** {result['description']}
        
        **Predicted Category:** {result['category']}
        
        **Confidence Score:** {result['confidence']:.2f}
        """
    except requests.exceptions.ConnectionError:
        return "❌ Error: Cannot connect to API. Make sure the backend is running on http://localhost:8000"
    except Exception as e:
        return f"❌ Error: {str(e)}"

# Gradio Interface
iface = gr.Interface(
    fn=predict_category,
    inputs=gr.Textbox(
        label="Product Description",
        placeholder="Enter product description...",
        lines=3
    ),
    outputs=gr.Markdown(label="Category Prediction"),
    title="🛍️ Product Category Classifier",
    description="Enter a product description and predict its category automatically!",
    examples=[
        ["Pamuklu kısa kollu erkek tişört"],
        ["Samsung akıllı telefon 128GB"],
        ["Roman kitabı Türkçe"],
        ["Çelik tencere seti"],
        ["Futbol topu"]
    ]
)

if __name__ == "__main__":
    iface.launch(share=True)


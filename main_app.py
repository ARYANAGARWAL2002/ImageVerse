import streamlit as st
from transformers import BlipForConditionalGeneration, BlipProcessor
import torch
from PIL import Image


@st.cache_resource
def load_model():
    print("Loading model...")
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
    model = model.to(device)
    processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
    print("Model loaded successfully!")
    return model, processor, device

a = '''
<style> #MainMenu {visibility: hidden;} footer {visibility: hidden;} </style>
'''

st.markdown(a, unsafe_allow_html=True)

def predict_step(image):
    print("Generating caption...")
    model, processor, device = load_model()
    inputs = processor(images=image, return_tensors="pt").to(device)
    output = model.generate(**inputs, max_length=50)
    caption = processor.decode(output[0], skip_special_tokens=True)
    print("Caption generated successfully!")    
    return caption

def app(username):
    st.title(f"Welcome, {username}!")
    uploaded_file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])

    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption='Uploaded Image', use_column_width=True)
        progress_bar = st.progress(0)
        status_text = st.empty()
        status_text.text("Loading model...")
        caption = predict_step(image)
        status_text.text("Caption generated!")
        st.success(f"Caption: {caption}")
    else:
        st.warning("Please upload an image to generate a caption.")

if __name__ == "__main__":
    username = st.text_input("Enter your name")
    if username:
        app(username)
        
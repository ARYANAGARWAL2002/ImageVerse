import streamlit as st
from transformers import BlipForConditionalGeneration, BlipProcessor
import torch
from PIL import Image
import requests
from io import BytesIO
from torchvision import transforms

# Ensure the correct initialization of Streamlit page
st.set_page_config(page_title=" Image Captioner", layout="wide")

# Function to load the model and processor
@st.cache_resource
def load_model():
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base").to(device)
    processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
    return model, processor, device

# Function to preprocess the image
def preprocess_image(image):
    transform = transforms.Compose([
        transforms.Resize((384, 384)),
        transforms.ToTensor(),
        transforms.Normalize((0.48145466, 0.4578275, 0.40821073), (0.26862954, 0.26130258, 0.27577711))
    ])
    image = transform(image)
    return image.unsqueeze(0)

def app(username):
    st.title(f"Welcome, {username} to the Image Captioner !")

    # Select upload method
    upload_method = st.radio("Upload image via", ["File", "URL"])

    image = None

    if upload_method == "File":
        uploaded_file = st.file_uploader("Choose an image file", type=["jpg", "jpeg", "png"])
        if uploaded_file is not None:
            image = Image.open(uploaded_file).convert("RGB")

    elif upload_method == "URL":
        url = st.text_input("Or enter an image URL")
        if url:
            try:
                response = requests.get(url)
                image = Image.open(BytesIO(response.content)).convert("RGB")
            except Exception as e:
                st.error(f"Error loading image: {e}")

    if image:
        st.image(image, caption="Uploaded Image", width=300)

        if st.button("Generate Caption"):
            with st.spinner("Generating caption..."):
                model, processor, device = load_model()
                image_preprocessed = preprocess_image(image).to(device)
                inputs = {"pixel_values": image_preprocessed}
                output = model.generate(**inputs, max_length=50, no_repeat_ngram_size=2)
                caption = processor.decode(output[0], skip_special_tokens=True)
                st.success(f"Caption: {caption}")

    # Enhanced feedback section
    st.header("Feedback")
    feedback = st.text_area("We'd love to hear your thoughts! Please share your feedback.")
    if st.button("Submit Feedback"):
        if feedback:
            st.success("Thank you for your feedback!")
        else:
            st.error("Please provide some feedback before submitting.")

if __name__ == "__main__":
    username = "Demo User"  # Placeholder username for demonstration
    app(username)

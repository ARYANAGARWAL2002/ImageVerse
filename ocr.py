import streamlit as st
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
import pytesseract
import traceback
import io

# Function to perform image pre-processing
def preprocess_image(image):
    # Convert to grayscale
    image = image.convert('L')
    # Apply contrast enhancement
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(2.0)
    # Apply sharpening filter
    image = image.filter(ImageFilter.SHARPEN)
    return image

# Function to perform OCR and draw bounding boxes on the image
def perform_ocr_with_bounding_boxes(image):
    try:
        # Perform OCR using pytesseract
        data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT)
        # Create a new image object with the original image
        annotated_image = image.copy()
        draw = ImageDraw.Draw(annotated_image)
        # Loop through the OCR data and draw bounding boxes
        for i in range(len(data['level'])):
            if data['text'][i]:
                x, y, w, h = data['left'][i], data['top'][i], data['width'][i], data['height'][i]
                draw.rectangle((x, y, x + w, y + h), outline='red')
        ocr_result = pytesseract.image_to_string(image)
        return annotated_image, ocr_result
    except Exception as e:
        st.error(f"An error occurred during OCR: {e}")
        traceback.print_exc()
        return None, None

# Streamlit app for OCR
def ocr_app():
    st.title("OCR (Optical Character Recognition)")
    st.write(""" This application allows you to upload an image containing text, and it will use OCR to extract the text from the image. """)
    uploaded_image = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
    if uploaded_image is not None:
        try:
            image = Image.open(uploaded_image)
            st.image(image, caption="Uploaded Image", use_column_width=True)
        except Exception as e:
            st.error(f"Error loading the image: {e}")
            return

        with st.expander("Pre-processing and Text Formatting Options"):
            apply_preprocessing = st.checkbox("Apply image pre-processing")
            font_style = st.radio("Font style", ["Normal", "Bold", "Italic"])

        if st.button("Generate OCR with Bounding Boxes"):
            if apply_preprocessing:
                with st.spinner("Preprocessing image..."):
                    preprocessed_image = preprocess_image(image)
                with st.spinner("Performing OCR and drawing bounding boxes..."):
                    annotated_image, ocr_result = perform_ocr_with_bounding_boxes(preprocessed_image)
            else:
                with st.spinner("Performing OCR and drawing bounding boxes..."):
                    annotated_image, ocr_result = perform_ocr_with_bounding_boxes(image)

            if annotated_image is None and ocr_result is None:
                st.warning("OCR failed. Please try again with a different image.")
            else:
                formatted_text = format_text(ocr_result, font_style)
                st.subheader("OCR Result:")
                st.write(formatted_text, unsafe_allow_html=True)
                st.subheader("Image with Bounding Boxes:")
                st.image(annotated_image, caption="Annotated Image", use_column_width=True)

                # Create a download button for the OCR text
                text_bytes = ocr_result.encode('utf-8')
                text_download = io.BytesIO(text_bytes)
                st.download_button(
                    label="Download OCR Text",
                    data=text_download,
                    file_name="ocr_text.txt",
                    mime="text/plain"
                )

# Function to format the OCR text
def format_text(text, font_style):
    if font_style == 'Bold':
        text = '<b>{}</b>'.format(text)
    elif font_style == 'Italic':
        text = '<i>{}</i>'.format(text)
    return text

# Main function
def main():
    ocr_app()

if __name__ == "__main__":
    main()
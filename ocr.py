import streamlit as st
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
import pytesseract
import traceback
import io
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from docx import Document


def preprocess_image(image):
    image = image.convert('L')
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(2.0)
    image = image.filter(ImageFilter.SHARPEN)
    image = image.filter(ImageFilter.GaussianBlur(radius=1))
    image = image.filter(ImageFilter.MedianFilter(size=3))
    image = image.filter(ImageFilter.EDGE_ENHANCE)
    return image

def perform_ocr(image):
    try:
        data = pytesseract.image_to_data(image, output_type=pytesseract.Output.DICT)
        annotated_image = image.copy()
        draw = ImageDraw.Draw(annotated_image)
        for i in range(len(data['level'])):
            if data['text'][i]:
                x, y, w, h = data['left'][i], data['top'][i], data['width'][i], data['height'][i]
                draw.rectangle((x, y, x + w, y + h), outline='red')
        ocr_text = pytesseract.image_to_string(image)
        return annotated_image, ocr_text
    except Exception as e:
        st.error(f"An error occurred during OCR: {e}")
        traceback.print_exc()
        return None, None

def format_text(text, font_style):
    if font_style == 'Bold':
        text = '<b>{}</b>'.format(text)
    elif font_style == 'Italic':
        text = '<i>{}</i>'.format(text)
    return text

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
                with st.spinner("Performing OCR..."):
                    annotated_image, ocr_text = perform_ocr(preprocessed_image)
            else:
                with st.spinner("Performing OCR..."):
                    annotated_image, ocr_text = perform_ocr(image)

            if annotated_image is None and ocr_text is None:
                st.warning("OCR failed. Please try again with a different image.")
            else:
                st.subheader("OCR Result:")
                st.write(format_text(ocr_text, font_style), unsafe_allow_html=True)
                st.subheader("Image with Bounding Boxes:")
                st.image(annotated_image, caption="Annotated Image", use_column_width=True)

                pdf_bytes = generate_pdf(ocr_text)
                word_bytes = generate_word(ocr_text)
                txt_bytes = ocr_text.encode('utf-8')

                if pdf_bytes is not None:
                    st.download_button(
                        label="Download as PDF",
                        data=pdf_bytes,
                        file_name="ocr_output.pdf",
                        mime="application/pdf"
                    )

                if word_bytes is not None:
                    st.download_button(
                        label="Download as Word",
                        data=word_bytes,
                        file_name="ocr_output.docx",
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
                    )

                if txt_bytes is not None:
                    st.download_button(
                        label="Download as TXT",
                        data=txt_bytes,
                        file_name="ocr_output.txt",
                        mime="text/plain"
                    )

def generate_pdf(ocr_text):
    try:
        pdf_file = io.BytesIO()
        doc = SimpleDocTemplate(pdf_file, pagesize=letter)
        elements = []
        formatted_text = format_text(ocr_text, 'Normal')
        elements.append(Paragraph(formatted_text, getSampleStyleSheet()["BodyText"]))
        doc.build(elements)
        return pdf_file.getvalue()
    except Exception as e:
        st.error(f"Error generating the PDF: {e}")
        traceback.print_exc()
        return None

def generate_word(ocr_text):
    try:
        doc = Document()
        formatted_text = format_text(ocr_text, 'Normal')
        doc.add_paragraph(formatted_text)
        doc_bytes = io.BytesIO()
        doc.save(doc_bytes)
        return doc_bytes.getvalue()
    except Exception as e:
        st.error(f"Error generating the Word document: {e}")
        traceback.print_exc()
        return None

def main():
    ocr_app()

if __name__ == "__main__":
    main()
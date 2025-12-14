import streamlit as st
from PIL import Image
import io
from streamlit_cropper import st_cropper
from user_database import store_user_history  # ✅ NEW

def compress_image(input_image, quality=80, crop_box=None):
    if crop_box:
        input_image = input_image.crop(crop_box)
    original_size = len(input_image.tobytes())
    best_quality = quality

    while quality >= 0:
        in_mem_file = io.BytesIO()
        input_image.save(in_mem_file, format='JPEG', quality=quality, optimize=True)
        in_mem_file.seek(0)
        compressed_image_size = len(in_mem_file.getvalue())
        if compressed_image_size <= original_size:
            best_quality = quality
            break
        else:
            quality -= 10

    in_mem_file = io.BytesIO()
    input_image.save(in_mem_file, format='JPEG', quality=best_quality, optimize=True)
    in_mem_file.seek(0)
    compressed_image = Image.open(in_mem_file)
    compressed_bytes = in_mem_file.getvalue()
    return compressed_image, compressed_bytes

def image_compression_and_enlarger_page():
    st.title("Image Compression and Enlarger")
    st.write("Upload an image to compress or enlarge it.")

    uploaded_file = st.file_uploader("Choose an image file", type=["jpg", "jpeg"])
    if uploaded_file:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(image, caption="Original Image", use_column_width=True)

        quality = st.slider("Compression/Enlargement Quality (JPEG)", min_value=0, max_value=100, value=80, step=1)

        crop_image = st.checkbox("Crop Image")
        if crop_image:
            cropped_image = st_cropper(image, realtime_update=True, box_color='#0000FF', aspect_ratio=(16, 9))
        else:
            cropped_image = image

        file_name = st.text_input("Enter a file name for the output image", "compressed_image")

        if st.button("Compress/Enlarge Image"):
            compressed_image, compressed_bytes = compress_image(cropped_image, quality=quality)

            st.image(compressed_image, caption="Compressed/Enlarged Image (JPEG)", use_column_width=True)

            original_size = len(uploaded_file.getvalue())
            compressed_size = len(compressed_bytes)
            st.write(f"Original size: {original_size / 1024:.2f} KB ({original_size} bytes)")
            st.write(f"Compressed/Enlarged size: {compressed_size / 1024:.2f} KB ({compressed_size} bytes)")

            # ✅ Log to user history
            if 'username' in st.session_state:
                store_user_history(
                    username=st.session_state['username'],
                    image_obj=compressed_image,
                    caption="Compressed image",
                    feature_used="Image Compression",  # ✅ required
                    original_size=original_size,
                    compressed_size=compressed_size,
                    ocr_text="Not Available"
                )
                st.success("✅ Compression logged in user history.")

            st.download_button(
                label="Download Compressed/Enlarged Image (JPEG)",
                data=compressed_bytes,
                file_name=f"{file_name}.jpg",
                mime="image/jpeg",
            )

def main():
    image_compression_and_enlarger_page()

if __name__ == "__main__":
    main()

import streamlit as st
from PIL import Image
import io
from streamlit_cropper import st_cropper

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
            
            original_size_kb = len(uploaded_file.getvalue()) / 1024
            compressed_size_kb = len(compressed_bytes) / 1024
            st.write(f"Original size: {original_size_kb:.2f} KB ({len(uploaded_file.getvalue())} bytes)")
            st.write(f"Compressed/Enlarged size: {compressed_size_kb:.2f} KB ({len(compressed_bytes)} bytes)")
            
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
import streamlit as st
from PIL import Image
import io

# Function to compress an image using JPEG format
def compress_image(input_image, quality=80):
    """ Compresses an image using the JPEG format with the specified quality.
    Args:
        input_image (PIL.Image): The input image to compress.
        quality (int, optional): The quality of the compressed image, from 0 (worst) to 100 (best). Defaults to 80.
    Returns:
        PIL.Image: The compressed image.
        int: The size of the compressed image in bytes.
    """
    in_mem_file = io.BytesIO()
    input_image.save(in_mem_file, format='JPEG', quality=quality, optimize=True)
    in_mem_file.seek(0)
    compressed_image_size = len(in_mem_file.getvalue())
    compressed_image = Image.open(in_mem_file)
    return compressed_image, compressed_image_size

# Function to display image compression page
def image_compression_page():
    st.title("Image Compression")
    st.write("Upload an image to compress it.")
    uploaded_file = st.file_uploader("Choose an image file", type=["jpg", "jpeg", "png"])
    if uploaded_file:
        image = Image.open(uploaded_file).convert("RGB")
        st.image(image, caption="Original Image", use_column_width=True)

        # Options for compression presets
        compression_presets = {
            "Low (20)": 20,
            "Medium (50)": 50,
            "High (80)": 80,
            "Maximum (100)": 100
        }
        compress_quality = st.selectbox("Compression Presets (JPEG)", list(compression_presets.keys()))
        download_type = st.selectbox("Download as", ["JPEG", "PNG"])

        # File naming option
        file_name = st.text_input("Enter a file name for the compressed image", "compressed_image")

        if st.button("Compress Image"):
            quality = compression_presets[compress_quality]
            compressed_image, compressed_size = compress_image(image, quality=quality)
            st.image(compressed_image, caption="Compressed Image", use_column_width=True)

            # Display the image sizes
            original_size_kb = len(uploaded_file.getvalue()) / 1024
            compressed_size_kb = compressed_size / 1024
            st.write(f"Original size: {original_size_kb:.2f} KB ({len(uploaded_file.getvalue())} bytes)")

            # Create download button for the compressed image
            compressed_buffer = io.BytesIO()
            if download_type == "JPEG":
                compressed_image.save(compressed_buffer, format='JPEG')
                file_extension = "jpg"
                mime_type = "image/jpeg"
            else:
                compressed_image.save(compressed_buffer, format='PNG')
                file_extension = "png"
                mime_type = "image/png"

            compressed_bytes = compressed_buffer.getvalue()
            compressed_size_download = len(compressed_bytes)
            st.write(f"Compressed size: {compressed_size_download / 1024:.2f} KB ({compressed_size_download} bytes)")
            st.download_button(
                label=f"Download Compressed Image ({download_type})",
                data=compressed_bytes,
                file_name=f"{file_name}.{file_extension}",
                mime=mime_type
            )

# Streamlit app
def main():
    image_compression_page()

if __name__ == "__main__":
    main()
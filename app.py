"""
The Crappy Cropper

A Streamlit web application that processes PDF files by:
- Cropping 0.25 inches from left and right margins
- Adding a 6mm label strip at the top of each page with file metadata

Author: John Chin
"""

import io
import zipfile
import os
from datetime import datetime
import streamlit as st
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from streamlit_lottie import st_lottie
import requests

st.set_page_config(page_title="The Crappy Cropper", page_icon="📄")

st.title("The Crappy Cropper")
st.markdown("""
Upload one or more PDF files to automatically crop a specified amount from both the **left** and **right** margins.
Note that this utility does NOT rotate the file for you. Your PDF must first be in the correct orientation.
For example, if your file is 36X24 and you crop 0.25 inches, it will be cropped to 35.5X24. If your file is 24X36 and you crop 0.25 inches, it will be cropped to 23.5X36.
The processed files will be available for download with a `.v2.pdf` suffix.
""")

# User-configurable crop amount (inches)
crop_inches = st.number_input(
    "Crop amount from each side (inches)",
    min_value=0.0,
    max_value=2.0,
    value=0.0,
    step=0.05,
    format="%.2f"
)

# Footer in small text at bottom right of UI
st.markdown("""
<style>
.footer {
    position: fixed;
    bottom: 0;
    right: 0;
    padding: 10px;
    font-size: 8px;
    color: #666;
}
</style>
<div class="footer">PUPS Tools and Utilities, 260320, John Chin</div>
""", unsafe_allow_html=True)


def create_label_strip(filename, date_modified, width_pts, height_pts, page_width_pts, total_height_pts):
    """
    Create a 6mm label strip with file info in large bold type, centered at the top of the page.

    Args:
        filename (str): Name of the PDF file
        date_modified (datetime): Date and time of file modification
        width_pts (float): Original page width in points
        height_pts (float): Original page height in points
        page_width_pts (float): Width of the page for label sizing
        total_height_pts (float): Total height of the expanded page including label strip

    Returns:
        io.BytesIO: Buffer containing the label strip PDF page
    """
    # 6mm in points (1 inch = 25.4mm = 72 points, so 6mm = 6/25.4 * 72 = ~17.008 points)
    strip_height = 6 / 25.4 * 72

    # Create label PDF in memory - full page size with label at the top
    label_buffer = io.BytesIO()
    c = canvas.Canvas(label_buffer, pagesize=(page_width_pts, total_height_pts))

    # Format dimensions in inches (1 point = 1/72 inch)
    width_in = width_pts / 72
    height_in = height_pts / 72
    dim_text = f"{width_in:.2f}\" x {height_in:.2f}\""

    # Format date
    date_str = date_modified.strftime("%Y-%m-%d %H:%M")

    # Create label text
    label_text = f"{filename}  |  Processed: {date_str}  |  Original: {dim_text}"

    # Draw text in large bold, centered in the label strip at the top of the page
    c.setFont("Helvetica-Bold", 14)
    text_width = c.stringWidth(label_text, "Helvetica-Bold", 14)
    x_position = (page_width_pts - text_width) / 2
    # Position label at the top of the page, centered vertically within the strip
    y_position = total_height_pts - strip_height + (strip_height - 14) / 2
    c.drawString(x_position, y_position, label_text)

    c.save()
    label_buffer.seek(0)
    return label_buffer


def process_pdf(uploaded_file, crop_inches=0.0):
    """
    Process a PDF file by adding a label strip and cropping margins.

    Args:
        uploaded_file: Streamlit uploaded file object
        crop_inches (float): Amount to crop from left and right margins in inches

    Returns:
        tuple: (new_filename, output_buffer) - The processed filename and PDF buffer
    """
    reader = PdfReader(uploaded_file)
    writer = PdfWriter()
    crop_points = crop_inches * 72  # Convert inches to points (72 points per inch)

    # Get file info
    filename = uploaded_file.name
    date_modified = datetime.now()  # Use current time as upload time

    # Define strip height constant (6mm in points)
    strip_height = 6 / 25.4 * 72

    for page in reader.pages:
        # Get original dimensions before any modifications
        lower_left = page.cropbox.lower_left
        upper_right = page.cropbox.upper_right
        orig_width = upper_right[0] - lower_left[0]
        orig_height = upper_right[1] - lower_left[1]

        # Calculate new total height with label strip added to the beginning (top)
        new_total_height = orig_height + strip_height

        # Create label strip positioned at the top of the expanded page
        label_buffer = create_label_strip(
            filename, date_modified, orig_width, orig_height, orig_width, new_total_height
        )

        # Create a new page with expanded height to accommodate the label strip
        label_reader = PdfReader(label_buffer)
        label_page = label_reader.pages[0]

        # Merge the original page content onto the label page (label at top, content below)
        label_page.merge_page(page)

        # Update the crop box to include the label strip at the beginning (top)
        new_lower_left_x = lower_left[0] + crop_points
        new_upper_right_x = upper_right[0] - crop_points
        new_upper_right_y = upper_right[1] + strip_height
        new_lower_left_y = lower_left[1]

        label_page.cropbox.lower_left = (new_lower_left_x, new_lower_left_y)
        label_page.cropbox.upper_right = (new_upper_right_x, new_upper_right_y)

        writer.add_page(label_page)

    output_buffer = io.BytesIO()
    writer.write(output_buffer)
    output_buffer.seek(0)

    original_filename = uploaded_file.name
    if original_filename.lower().endswith(".pdf"):
        new_filename = original_filename[:-4] + ".v2.pdf"
    else:
        new_filename = original_filename + ".v2.pdf"

    return new_filename, output_buffer


uploaded_files = st.file_uploader(
    "Choose PDF file(s)",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    processed_files = []
    progress_bar = st.progress(0)
    status_text = st.empty()

    for i, uploaded_file in enumerate(uploaded_files):
        status_text.text(f"Processing {uploaded_file.name}... ({i + 1}/{len(uploaded_files)})")
        try:
            new_filename, output_buffer = process_pdf(uploaded_file, crop_inches)
            processed_files.append((new_filename, output_buffer))
        except Exception as e:
            st.error(f"Error processing {uploaded_file.name}: {e}")
        progress_bar.progress((i + 1) / len(uploaded_files))

    status_text.empty()
    progress_bar.empty()

    if processed_files:
        st.success(f"Successfully processed {len(processed_files)} file(s)!")
        # Lottie animation for success
        try:
            lottie_url = "https://lottie.host/4b880241-942d-4223-8f4c-4467038a7e66/5X8z1x8X1x.json"
            r = requests.get(lottie_url, timeout=5)
            if r.status_code == 200:
                lottie_json = r.json()
                st_lottie(lottie_json, height=200, key="success")
            else:
                st.balloons()
        except:
            st.balloons()

        if len(processed_files) == 1:
            filename, buffer = processed_files[0]
            st.download_button(
                label="Download Cropped PDF",
                data=buffer,
                file_name=filename,
                mime="application/pdf"
            )
        else:
            zip_buffer = io.BytesIO()
            with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
                for filename, buffer in processed_files:
                    zip_file.writestr(filename, buffer.getvalue())
            zip_buffer.seek(0)

            st.download_button(
                label=f"Download All ({len(processed_files)} files) as ZIP",
                data=zip_buffer,
                file_name="cropped_pdfs.zip",
                mime="application/zip"
            )

            with st.expander("Download individual files"):
                for filename, buffer in processed_files:
                    st.download_button(
                        label=f"Download {filename}",
                        data=buffer,
                        file_name=filename,
                        mime="application/pdf"
                    )

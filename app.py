import io
import zipfile
import streamlit as st
from pypdf import PdfReader, PdfWriter

st.set_page_config(page_title="PDF Margin Cropper", page_icon="📄")

st.title("PDF Margin Cropper")
st.markdown("""
Upload one or more PDF files to automatically crop 0.25 inches from both the **left** and **right** margins.
The processed files will be available for download with a `.v2.pdf` suffix.
""")


def process_pdf(uploaded_file):
    reader = PdfReader(uploaded_file)
    writer = PdfWriter()
    crop_points = 18

    for page in reader.pages:
        lower_left = page.cropbox.lower_left
        upper_right = page.cropbox.upper_right

        new_lower_left_x = lower_left[0] + crop_points
        new_upper_right_x = upper_right[0] - crop_points

        page.cropbox.lower_left = (new_lower_left_x, lower_left[1])
        page.cropbox.upper_right = (new_upper_right_x, upper_right[1])

        writer.add_page(page)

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
            new_filename, output_buffer = process_pdf(uploaded_file)
            processed_files.append((new_filename, output_buffer))
        except Exception as e:
            st.error(f"Error processing {uploaded_file.name}: {e}")
        progress_bar.progress((i + 1) / len(uploaded_files))

    status_text.empty()
    progress_bar.empty()

    if processed_files:
        st.success(f"Successfully processed {len(processed_files)} file(s)!")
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

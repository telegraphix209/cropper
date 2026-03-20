# PDF Margin Cropper

A Streamlit web application that processes PDF files by cropping margins and adding metadata label strips.

## Author

**John Chin**

## Features

- **Margin Cropping**: Automatically crops 0.25 inches from both left and right margins
- **Label Strip**: Adds a 6mm label strip at the top of each page containing:
  - Filename
  - Date modified (upload timestamp)
  - Original page dimensions (in inches)
- **Batch Processing**: Supports uploading and processing multiple PDF files at once
- **ZIP Download**: Download all processed files as a ZIP archive

## Requirements

- Python 3.x
- streamlit
- pypdf
- reportlab

## Installation

```bash
pip3 install -r requirements.txt
```

## Usage

```bash
streamlit run app.py
```

Then open your browser to `http://localhost:8501` (or the port shown in the terminal).

## How It Works

1. Upload one or more PDF files using the file uploader
2. The app processes each file:
   - Creates a 6mm label strip with file metadata at the top of each page
   - Crops 0.25 inches from the left and right margins
3. Download the processed files individually or as a ZIP archive

## Output

Processed files are named with a `.v2.pdf` suffix (e.g., `document.pdf` becomes `document.v2.pdf`).

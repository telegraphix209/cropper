# Getting Started

<cite>
**Referenced Files in This Document**
- [app.py](file://app.py)
- [requirements.txt](file://requirements.txt)
</cite>

## Table of Contents
1. [Introduction](#introduction)
2. [Prerequisites and System Requirements](#prerequisites-and-system-requirements)
3. [Installation](#installation)
4. [Running the Application Locally](#running-the-application-locally)
5. [Web Interface Walkthrough](#web-interface-walkthrough)
6. [Verification Steps](#verification-steps)
7. [Troubleshooting Guide](#troubleshooting-guide)
8. [Conclusion](#conclusion)

## Introduction
PDF Margin Cropper is a simple web application built with Streamlit that allows you to automatically crop the left and right margins of PDF pages. The application removes 0.25 inches from both the left and right edges of each page and provides a downloadable cropped version with a `.v2.pdf` suffix.

## Prerequisites and System Requirements
- Python 3.7 or higher
- pip package manager
- Internet connection for downloading dependencies
- Web browser (Chrome, Firefox, Safari, or Edge)
- Basic familiarity with command-line interfaces

**Section sources**
- [requirements.txt:1-3](file://requirements.txt#L1-L3)

## Installation
Follow these steps to install and set up the PDF Margin Cropper application:

1. **Create a project directory**
   - Create a new folder for your project (e.g., `pdf-cropper`)
   - Navigate to the project directory in your terminal/command prompt

2. **Install dependencies**
   - Run the following command to install all required packages:
     ```
     pip install -r requirements.txt
     ```
   - This installs:
     - Streamlit: The web application framework
     - PyPDF: PDF processing library

3. **Verify installation**
   - Check that both packages are installed by running:
     ```
     pip list | grep -E "(streamlit|pypdf)"
     ```

**Section sources**
- [requirements.txt:1-3](file://requirements.txt#L1-L3)

## Running the Application Locally
To start the PDF Margin Cropper web application:

1. **Navigate to your project directory**
   - Open your terminal/command prompt
   - Change to the directory containing `app.py`

2. **Launch the Streamlit application**
   - Run the following command:
     ```
     streamlit run app.py
     ```

3. **Access the application**
   - Open your web browser and go to the local URL displayed in your terminal (typically `http://localhost:8501`)

4. **Stop the application**
   - Press `Ctrl+C` in the terminal to stop the Streamlit server

**Section sources**
- [app.py:1-11](file://app.py#L1-L11)

## Web Interface Walkthrough
The PDF Margin Cropper web interface consists of several key elements:

### Page Layout
- **Page Title**: "PDF Margin Cropper" appears prominently at the top
- **Instructions**: Clear description explaining the automatic cropping process
- **File Upload Area**: Centralized area for PDF file selection
- **Processing Results**: Success messages and download button

### Upload Process
1. **Select PDF File**
   - Click the upload area or drag-and-drop a PDF file
   - The system accepts only PDF files (.pdf extension)

2. **Automatic Processing**
   - The application crops 0.25 inches from both left and right margins
   - Each page in the PDF is processed individually
   - Processing occurs immediately after file selection

3. **Download Result**
   - A success message appears upon completion
   - Download button becomes available for the cropped PDF
   - Output filename follows the pattern: `{original_name}.v2.pdf`

### Visual Elements
- **Success Animation**: Confetti effect appears when processing completes
- **Error Handling**: Clear error messages for processing failures
- **Responsive Design**: Works well on various screen sizes

**Section sources**
- [app.py:7-11](file://app.py#L7-L11)
- [app.py:13](file://app.py#L13)
- [app.py:15-56](file://app.py#L15-L56)

## Verification Steps
After installation and startup, verify everything works correctly:

1. **Application Launch**
   - Confirm the Streamlit interface loads without errors
   - Verify the page title displays correctly
   - Check that the upload area is visible

2. **Basic Functionality Test**
   - Upload a small test PDF file
   - Verify the processing completes successfully
   - Confirm the download button appears
   - Check that the output file has the `.v2.pdf` extension

3. **Error Handling Test**
   - Try uploading a non-PDF file
   - Verify appropriate error messaging
   - Test with corrupted PDF files
   - Confirm graceful error handling

4. **Output Verification**
   - Open the downloaded cropped PDF
   - Verify that margins have been reduced by 0.25 inches on both sides
   - Compare with the original file to confirm changes

**Section sources**
- [app.py:15-56](file://app.py#L15-L56)

## Troubleshooting Guide

### Common Installation Issues

**Problem**: Dependencies fail to install
- **Solution**: 
  - Update pip: `pip install --upgrade pip`
  - Install in a virtual environment: `python -m venv pdf_env && pdf_env/bin/activate`
  - Retry installation with clean cache: `pip install --no-cache-dir -r requirements.txt`

**Problem**: Streamlit not found after installation
- **Solution**:
  - Verify installation: `pip show streamlit`
  - Check PATH environment variable
  - Reinstall: `pip uninstall streamlit && pip install streamlit`

### Runtime Issues

**Problem**: Application fails to start
- **Solution**:
  - Check Python version compatibility (3.7+)
  - Verify all dependencies are installed
  - Try running with verbose logging: `streamlit run app.py -- --log.cli.level=DEBUG`

**Problem**: PDF processing errors
- **Solution**:
  - Test with different PDF files
  - Verify PDF is not password-protected
  - Check file corruption
  - Ensure sufficient disk space for temporary files

**Problem**: Upload button not responding
- **Solution**:
  - Check browser compatibility
  - Disable ad blockers temporarily
  - Try different browsers
  - Clear browser cache and cookies

### Performance Considerations

**Large PDF Files**
- Processing time increases with file size
- Consider splitting large documents
- Monitor memory usage during processing

**Memory Issues**
- Very large PDFs may cause memory errors
- Close other applications during processing
- Consider processing PDFs in smaller batches

**Network Issues**
- Initial downloads require internet connectivity
- Ensure stable internet connection
- Proxy settings may affect downloads

**Section sources**
- [app.py:54-56](file://app.py#L54-L56)

## Conclusion
PDF Margin Cropper provides a straightforward solution for automatically cropping PDF margins. The application requires minimal setup and offers immediate results with a user-friendly interface. By following the installation and verification steps outlined above, you should be able to successfully deploy and use the application for your PDF processing needs.

For advanced customization or additional features, consider extending the application by adding support for different margin sizes, batch processing capabilities, or additional PDF manipulation features.
# User Guide

<cite>
**Referenced Files in This Document**
- [app.py](file://app.py)
- [requirements.txt](file://requirements.txt)
</cite>

## Table of Contents
1. [Introduction](#introduction)
2. [Getting Started](#getting-started)
3. [Supported Formats and Limits](#supported-formats-and-limits)
4. [User Workflow](#user-workflow)
5. [Cropping Algorithm Details](#cropping-algorithm-details)
6. [Examples and Use Cases](#examples-and-use-cases)
7. [Best Practices](#best-practices)
8. [User Interface Elements](#user-interface-elements)
9. [Error Messages and Troubleshooting](#error-messages-and-troubleshooting)
10. [Technical Notes](#technical-notes)

## Introduction
PDF Margin Cropper is a web-based tool designed to automatically crop margins from PDF documents. The application removes 0.25 inches from both the left and right margins of each page, effectively reducing whitespace and potentially saving paper when printing. The processed PDF receives a `.v2.pdf` suffix to distinguish it from the original.

## Getting Started
To use PDF Margin Cropper, simply navigate to the application in your web browser. No installation is required beyond meeting the system requirements outlined below.

**System Requirements**
- Web browser (Chrome, Firefox, Safari, Edge)
- Internet connection
- PDF file to process

**Installation**
The application requires two Python packages:
- Streamlit: Web framework for building the user interface
- PyPDF: PDF processing library for reading and writing PDF files

These dependencies are specified in the requirements file and will be installed automatically when you set up the application environment.

## Supported Formats and Limits
**File Format**
- Only PDF files are supported for upload and processing
- The application accepts standard PDF documents regardless of content type (text, images, mixed content)

**File Size Limitations**
- The application does not impose explicit file size limits in the code
- Practical limits are determined by your browser's memory capacity and network bandwidth
- Very large PDFs may cause processing delays or browser performance issues

**Processing Scope**
- The application processes all pages in the uploaded PDF
- Each page undergoes identical margin cropping operations
- Page order and document structure are preserved

## User Workflow
The PDF Margin Cropper follows a straightforward four-step process:

### Step 1: Upload PDF
- Click the "Choose a PDF file" button
- Select a PDF document from your device
- Supported file types: .pdf

### Step 2: Automatic Processing
- The application reads the PDF using PyPDF
- For each page, the system crops 0.25 inches from both left and right margins
- The processed pages are combined into a new PDF

### Step 3: Review Results
- A success message appears upon completion
- Confetti animation indicates successful processing
- The processed PDF is ready for download

### Step 4: Download Processed PDF
- Click the "Download Cropped PDF" button
- The processed file saves with a `.v2.pdf` suffix appended to the original filename

```mermaid
flowchart TD
A["User Uploads PDF"] --> B["Application Validates File Type"]
B --> C["PyPDF Reads PDF Content"]
C --> D["Iterates Through Each Page"]
D --> E["Crops 0.25 Inches From Left and Right Margins"]
E --> F["Creates New PDF with Cropped Pages"]
F --> G["Displays Success Message"]
G --> H["User Downloads Processed PDF"]
```

**Section sources**
- [app.py:13-13](file://app.py#L13)
- [app.py:15-55](file://app.py#L15-L55)

## Cropping Algorithm Details
The margin cropping algorithm operates on the PDF page coordinate system using points as the unit of measurement.

### Conversion Calculation
- **0.25 inches = 18 points**
- This conversion is implemented in the code using a fixed point value of 18
- The calculation is based on the standard PDF coordinate system where 1 inch equals 72 points

### Processing Method
For each page, the algorithm:
1. Retrieves the current crop box coordinates
2. Adds 18 points to the x-coordinate of the lower-left corner (expanding left margin)
3. Subtracts 18 points from the x-coordinate of the upper-right corner (contracting right margin)
4. Updates the page's crop box with the new coordinates
5. Preserves the y-coordinates unchanged

### Coordinate System Behavior
- The algorithm modifies only the horizontal (x-axis) coordinates
- Vertical (y-axis) dimensions remain unaffected
- Crop box adjustments are applied uniformly across all pages

```mermaid
sequenceDiagram
participant User as "User"
participant App as "PDF Margin Cropper"
participant PyPDF as "PyPDF Library"
participant Output as "Processed PDF"
User->>App : Upload PDF File
App->>PyPDF : Initialize PdfReader
PyPDF-->>App : PDF Reader Object
App->>PyPDF : Iterate Through Pages
loop For Each Page
App->>PyPDF : Get Current Crop Box
App->>App : Calculate New Coordinates<br/>Add 18 Points to Left<br/>Subtract 18 Points from Right
App->>PyPDF : Apply Crop Box Changes
end
App->>PyPDF : Write to Output Buffer
PyPDF-->>App : Processed PDF Bytes
App->>Output : Save with .v2.pdf Suffix
App-->>User : Download Button Available
```

**Section sources**
- [app.py:20-20](file://app.py#L20)
- [app.py:22-32](file://app.py#L22-L32)

## Examples and Use Cases
**Common Use Cases**
- **Print Optimization**: Reducing white space around printed documents to save paper
- **E-book Preparation**: Adjusting margins for better screen reading on mobile devices
- **Document Archiving**: Standardizing margins for digital document storage
- **Academic Publishing**: Preparing manuscripts for submission to publishers

**Example Scenarios**
- **Scenario 1**: A 100-page PDF with 0.5-inch white borders on each side becomes a 100-page PDF with 0.25-inch borders on each side
- **Scenario 2**: A scanned document with excessive margins due to scanning equipment calibration
- **Scenario 3**: A PDF exported from a word processor with default wide margins

**Expected Results**
- Each page loses 0.5 inches total width (0.25 inches from each side)
- Page height remains unchanged
- Document structure and content integrity are preserved
- File size may decrease slightly due to reduced whitespace

## Best Practices
**Optimal Results**
- Use high-quality source PDFs for best results
- Ensure documents are properly oriented before processing
- Test with a small document first to verify expected results
- Keep original PDFs for backup purposes

**File Preparation**
- Remove passwords or restrictions that might prevent editing
- Verify document permissions allow for content modification
- Consider document complexity when estimating processing time

**Post-processing**
- Always review the processed PDF before printing or archiving
- Compare before and after versions to confirm expected changes
- Save both original and processed versions for reference

## User Interface Elements
The application provides a clean, intuitive interface designed for simplicity:

### Main Interface Components
- **Page Title**: "PDF Margin Cropper" displayed prominently
- **Upload Area**: Prominent file uploader labeled "Choose a PDF file"
- **Success Notification**: Green success message with confetti animation
- **Download Button**: Prominent button for accessing the processed PDF

### Visual Feedback
- Real-time processing status updates
- Animated confetti celebration upon successful completion
- Clear filename indication with automatic `.v2.pdf` suffix
- Error messaging for processing failures

### Responsive Design
- Optimized for various screen sizes
- Mobile-friendly touch targets
- Clear visual hierarchy emphasizing primary actions

## Error Messages and Troubleshooting
The application handles errors gracefully with user-friendly messaging:

### Common Error Scenarios
**Invalid File Type**
- Symptom: Error message indicating processing failure
- Cause: Non-PDF file uploaded or corrupted PDF
- Solution: Verify file extension is .pdf and file integrity

**Large File Processing**
- Symptom: Slow processing or browser performance issues
- Cause: Excessive memory usage from very large PDFs
- Solution: Split large documents into smaller sections

**Browser Compatibility Issues**
- Symptom: Upload failures or processing errors
- Cause: Browser-specific limitations or security restrictions
- Solution: Try a different browser or update current browser

### Troubleshooting Steps
1. **Verify File Integrity**: Ensure the PDF opens correctly in another viewer
2. **Check File Size**: Large files may require more processing time
3. **Test Browser Compatibility**: Try Chrome, Firefox, Safari, or Edge
4. **Clear Browser Cache**: Remove temporary files that might interfere
5. **Retry Upload**: Refresh the page and attempt upload again

### Error Recovery
- The application displays specific error messages for different failure modes
- Users can retry processing after resolving the underlying issue
- Original file remains unchanged throughout the process

**Section sources**
- [app.py:54-55](file://app.py#L54-L55)

## Technical Notes
**Implementation Details**
- Built with Streamlit for rapid web application development
- Uses PyPDF for robust PDF manipulation capabilities
- Processes PDFs server-side without client-side PDF libraries
- Maintains document structure and metadata integrity

**Performance Considerations**
- Processing time scales with document size and complexity
- Memory usage increases proportionally with file size
- Large documents may require several seconds to process

**Security Features**
- PDFs are processed in-memory without permanent storage
- No external file system access is performed
- All processing occurs within the application environment

**Extensibility Opportunities**
- Algorithm can be modified to support different margin values
- Additional cropping directions could be implemented
- Batch processing capabilities could be added for multiple files
# PDF & Image Combiner - Flask Application

A Flask web application that allows you to combine multiple PDF files and images into a single PDF document. You can upload as many files as you want, and the application will merge them in the order they were added.

## Features

- 🎯 **Drag & Drop Upload** - Easily upload files by dragging and dropping
- 📄 **PDF Support** - Combine multiple PDF files
- 🖼️ **Image Support** - Convert and combine images (PNG, JPG, JPEG, GIF, BMP, TIFF)
- 🔄 **Easy Merging** - Merge PDFs and images in any order
- 💾 **Download** - Download your combined PDF
- 🗑️ **File Management** - Delete old combined PDFs
- 📱 **Responsive Design** - Works on desktop and mobile devices

## Supported File Formats

- **Documents**: PDF
- **Images**: PNG, JPG, JPEG, GIF, BMP, TIFF

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone or navigate to the project directory:**
   ```bash
   cd /path/to/pdf_combiner
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. **Start the Flask application:**
   ```bash
   python app.py
   ```

2. **Open your browser and navigate to:**
   ```
   http://localhost:5000
   ```

3. **Using the Application:**
   - **Step 1**: Drag and drop files or click to select files to upload
   - **Step 2**: Optionally enter a custom name for the output PDF
   - **Step 3**: Click "Combine Files" to merge them
   - **Step 4**: Download the combined PDF from the list below

## Project Structure

```
pdf_combiner/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Web interface template
├── static/
│   └── style.css         # Styling for the web interface
├── uploads/              # Temporary storage for uploaded files
└── combined_pdfs/        # Storage for combined PDF files
```

## API Endpoints

### POST /upload
Upload files for combining
- **Parameters**: Multiple files in `files` form field
- **Response**: JSON with file info and count

### POST /combine
Combine uploaded files into a single PDF
- **Body**: JSON with files list and output name
- **Response**: JSON with success status and filename

### GET /download/<filename>
Download a combined PDF file
- **Parameters**: Filename in URL path
- **Response**: PDF file download

### GET /files
List all available combined PDFs
- **Response**: JSON with file list, sizes, and creation dates

### POST /cleanup
Delete a specific combined PDF
- **Body**: JSON with filename
- **Response**: JSON with success status

## Configuration

Edit `app.py` to modify:

```python
UPLOAD_FOLDER = 'uploads'           # Temporary upload folder
COMBINED_FOLDER = 'combined_pdfs'   # Output folder
MAX_FILE_SIZE = 50 * 1024 * 1024    # 50MB max file size
```

## How It Works

1. **File Upload**: Files are uploaded to the temporary `uploads` folder
2. **Image Conversion**: Images are converted to PDF format using PIL
3. **PDF Merging**: All PDFs (original and converted) are merged using PyPDF2
4. **Output**: The combined PDF is saved to the `combined_pdfs` folder
5. **Cleanup**: Temporary files are automatically deleted after combining

## Troubleshooting

### Issue: "File too large" error
**Solution**: Increase `MAX_FILE_SIZE` in `app.py` or split your upload into smaller batches

### Issue: Image colors look wrong
**Solution**: The app converts images to RGB format for PDF compatibility. Transparency will be removed.

### Issue: PDF won't open
**Solution**: Try combining fewer files or check that uploaded files are valid

### Issue: Port 5000 already in use
**Solution**: Change the port in `app.py`:
```python
app.run(debug=True, port=5001)  # Use different port
```

## Performance Tips

- Combine files in smaller batches for faster processing
- Keep images at reasonable resolutions to reduce file size
- Delete old combined PDFs from the list to free up space

## Requirements

- Flask: Web framework
- Pillow: Image processing
- PyPDF2: PDF manipulation
- Werkzeug: WSGI utilities and file upload handling

## License

This project is free to use and modify for personal or commercial purposes.

## Support

For issues or questions, ensure:
1. All dependencies are installed: `pip install -r requirements.txt`
2. Python version is 3.7 or higher
3. The required folders exist: `uploads/` and `combined_pdfs/`
4. You have write permissions in the application directory

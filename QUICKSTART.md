# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
python app.py
```

### Step 3: Open in Browser
Navigate to: **http://localhost:5000**

---

## 📖 Basic Usage

1. **Upload Files**
   - Click the upload area or drag and drop your PDF files and images
   - Supported formats: PDF, PNG, JPG, JPEG, GIF, BMP, TIFF

2. **Configure Output**
   - Enter a name for your combined PDF (optional)
   - Default name: `combined_document`

3. **Combine**
   - Click "Combine Files" button
   - Wait for processing to complete

4. **Download**
   - Your combined PDF appears in the "Combined PDFs" section
   - Click "Download" to save it

---

## 📁 File Organization

```
pdf_combiner/
├── app.py                          # Main application
├── test.py                         # Test suite
├── requirements.txt                # Dependencies
├── README.md                       # Full documentation
├── QUICKSTART.md                   # This file
├── templates/
│   └── index.html                 # Web interface
├── static/
│   └── style.css                  # Styling
├── uploads/                        # Temporary upload storage
└── combined_pdfs/                 # Output storage
```

---

## 💡 Tips

- **Batch Processing**: Upload 10-20 files at a time for best performance
- **File Sizes**: Keep images at reasonable resolutions (< 5MB each)
- **Output Size**: Combined PDFs are stored in `combined_pdfs/` folder
- **Clean Up**: Delete old PDFs from the list to free up space

---

## 🔧 Customization

### Change Port
Edit `app.py` and modify:
```python
app.run(debug=True, port=8000)  # Use port 8000 instead
```

### Increase Upload Limit
Edit `app.py` and modify:
```python
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB
```

### Add More Image Formats
Edit `app.py` and modify:
```python
ALLOWED_EXTENSIONS = {'pdf', 'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff', 'webp'}
```

---

## 🆘 Troubleshooting

**Q: Port 5000 is already in use**
A: Change the port in `app.py` to `5001`, `8000`, etc.

**Q: "Module not found" error**
A: Run `pip install -r requirements.txt`

**Q: Can't upload large files**
A: Increase `MAX_FILE_SIZE` in `app.py`

**Q: Images look weird in PDF**
A: Images are converted to RGB for PDF compatibility

---

## 🎯 What This App Does

✅ Uploads multiple PDF files  
✅ Uploads multiple image files  
✅ Converts images to PDF  
✅ Merges all PDFs in order  
✅ Downloads combined PDF  
✅ Manages file storage  

---

Enjoy combining your documents! 📄✨

import os
import io
from flask import Flask, render_template, request, jsonify, send_file
from PIL import Image
from PyPDF2 import PdfMerger
from werkzeug.utils import secure_filename
from datetime import datetime

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'uploads'
COMBINED_FOLDER = 'combined_pdfs'
ALLOWED_EXTENSIONS = {'pdf', 'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff'}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)
if not os.path.exists(COMBINED_FOLDER):
    os.makedirs(COMBINED_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['COMBINED_FOLDER'] = COMBINED_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def convert_image_to_pdf(image_path):
    """Convert an image file to a PDF file"""
    img = Image.open(image_path)
    
    # Convert RGBA to RGB for PDF compatibility
    if img.mode in ('RGBA', 'LA', 'P'):
        rgb_img = Image.new('RGB', img.size, (255, 255, 255))
        rgb_img.paste(img, mask=img.split()[-1] if img.mode in ('RGBA', 'LA') else None)
        img = rgb_img
    
    # Convert image to RGB if needed
    if img.mode != 'RGB':
        img = img.convert('RGB')
    
    pdf_path = image_path + '.pdf'
    img.save(pdf_path, 'PDF')
    return pdf_path


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_files():
    """Handle file uploads"""
    if 'files' not in request.files:
        return jsonify({'error': 'No files provided'}), 400
    
    files = request.files.getlist('files')
    
    if not files or len(files) == 0:
        return jsonify({'error': 'No files selected'}), 400
    
    uploaded_info = []
    temp_files = []
    
    for file in files:
        if file.filename == '':
            continue
        
        if not allowed_file(file.filename):
            return jsonify({'error': f'File {file.filename} not allowed. Allowed formats: {", ".join(ALLOWED_EXTENSIONS)}'}), 400
        
        filename = secure_filename(file.filename)
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(file_path)
        
        uploaded_info.append({
            'filename': filename,
            'path': file_path,
            'type': filename.rsplit('.', 1)[1].lower()
        })
        temp_files.append(file_path)
    
    return jsonify({
        'success': True,
        'files': uploaded_info,
        'count': len(uploaded_info)
    })


@app.route('/combine', methods=['POST'])
def combine_files():
    """Combine uploaded PDFs and images into a single PDF"""
    data = request.get_json()
    files_info = data.get('files', [])
    output_name = data.get('output_name', 'combined_document')
    
    if not files_info or len(files_info) == 0:
        return jsonify({'error': 'No files provided to combine'}), 400
    
    merger = PdfMerger()
    temp_pdf_files = []
    
    try:
        for file_info in files_info:
            file_path = file_info['path']
            file_type = file_info['type']
            
            # Verify file exists
            if not os.path.exists(file_path):
                return jsonify({'error': f'File {file_info["filename"]} not found'}), 400
            
            if file_type == 'pdf':
                merger.append(file_path)
            else:
                # Convert image to PDF and append
                pdf_path = convert_image_to_pdf(file_path)
                temp_pdf_files.append(pdf_path)
                merger.append(pdf_path)
        
        # Generate output filename
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_filename = f"{output_name}_{timestamp}.pdf"
        output_path = os.path.join(app.config['COMBINED_FOLDER'], output_filename)
        
        # Write combined PDF
        merger.write(output_path)
        merger.close()
        
        return jsonify({
            'success': True,
            'message': f'Combined PDF created successfully',
            'filename': output_filename,
            'file_size': os.path.getsize(output_path)
        })
    
    except Exception as e:
        merger.close()
        return jsonify({'error': f'Error combining files: {str(e)}'}), 500
    
    finally:
        # Clean up temporary PDF files created from images
        for temp_pdf in temp_pdf_files:
            if os.path.exists(temp_pdf):
                os.remove(temp_pdf)
        
        # Clean up uploaded files
        for file_info in files_info:
            file_path = file_info['path']
            if os.path.exists(file_path):
                os.remove(file_path)


@app.route('/download/<filename>')
def download_file(filename):
    """Download the combined PDF"""
    file_path = os.path.join(app.config['COMBINED_FOLDER'], filename)
    
    if not os.path.exists(file_path):
        return jsonify({'error': 'File not found'}), 404
    
    return send_file(file_path, as_attachment=True, download_name=filename)


@app.route('/files', methods=['GET'])
def list_files():
    """List all combined PDFs available for download"""
    files = []
    
    if os.path.exists(app.config['COMBINED_FOLDER']):
        for filename in os.listdir(app.config['COMBINED_FOLDER']):
            filepath = os.path.join(app.config['COMBINED_FOLDER'], filename)
            if os.path.isfile(filepath):
                files.append({
                    'filename': filename,
                    'size': os.path.getsize(filepath),
                    'created': datetime.fromtimestamp(os.path.getctime(filepath)).isoformat()
                })
    
    return jsonify({'files': sorted(files, key=lambda x: x['created'], reverse=True)})


@app.route('/cleanup', methods=['POST'])
def cleanup_old_files():
    """Delete a specific combined PDF file"""
    data = request.get_json()
    filename = data.get('filename')
    
    if not filename:
        return jsonify({'error': 'No filename provided'}), 400
    
    file_path = os.path.join(app.config['COMBINED_FOLDER'], filename)
    
    # Security check - ensure file is in the combined folder
    if not os.path.abspath(file_path).startswith(os.path.abspath(app.config['COMBINED_FOLDER'])):
        return jsonify({'error': 'Invalid file path'}), 400
    
    try:
        if os.path.exists(file_path):
            os.remove(file_path)
            return jsonify({'success': True, 'message': 'File deleted successfully'})
        else:
            return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': f'Error deleting file: {str(e)}'}), 500


@app.errorhandler(413)
def request_entity_too_large(error):
    return jsonify({'error': 'File too large. Maximum file size is 50MB'}), 413


if __name__ == '__main__':
    app.run(debug=True, port=5000)

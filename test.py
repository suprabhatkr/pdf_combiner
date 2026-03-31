#!/usr/bin/env python3
"""
Test script to verify PDF Combiner functionality
"""

from app import app
import os
import json
from PIL import Image
import tempfile

def test_app_structure():
    """Test that the app has all necessary routes"""
    print("Testing Flask app structure...")
    
    routes = [rule.rule for rule in app.url_map.iter_rules()]
    required_routes = ['/', '/upload', '/combine', '/download/<filename>', '/files', '/cleanup']
    
    for route in required_routes:
        if route in routes:
            print(f"  ✓ Route {route} found")
        else:
            print(f"  ✗ Route {route} NOT found")
    
    print()

def test_directories():
    """Test that required directories exist"""
    print("Testing directory structure...")
    
    directories = ['uploads', 'combined_pdfs', 'templates', 'static']
    
    for directory in directories:
        if os.path.exists(directory):
            print(f"  ✓ Directory {directory} exists")
        else:
            print(f"  ✗ Directory {directory} NOT found")
    
    print()

def test_files():
    """Test that required files exist"""
    print("Testing required files...")
    
    files = [
        'app.py',
        'requirements.txt',
        'README.md',
        'templates/index.html',
        'static/style.css'
    ]
    
    for file in files:
        if os.path.exists(file):
            print(f"  ✓ File {file} exists")
        else:
            print(f"  ✗ File {file} NOT found")
    
    print()

def create_test_image():
    """Create a test image for testing"""
    print("Creating test image...")
    
    img = Image.new('RGB', (200, 200), color='red')
    test_image_path = 'test_image.png'
    img.save(test_image_path)
    
    print(f"  ✓ Test image created: {test_image_path}")
    return test_image_path

def test_image_to_pdf():
    """Test image to PDF conversion"""
    print("Testing image to PDF conversion...")
    
    test_image = create_test_image()
    
    try:
        from app import convert_image_to_pdf
        pdf_path = convert_image_to_pdf(test_image)
        
        if os.path.exists(pdf_path):
            print(f"  ✓ Image converted to PDF: {pdf_path}")
            os.remove(pdf_path)
            os.remove(test_image)
            return True
        else:
            print(f"  ✗ PDF conversion failed")
            return False
    except Exception as e:
        print(f"  ✗ Error: {str(e)}")
        if os.path.exists(test_image):
            os.remove(test_image)
        return False
    
    print()

def main():
    print("=" * 50)
    print("PDF Combiner - Application Test Suite")
    print("=" * 50)
    print()
    
    test_app_structure()
    test_directories()
    test_files()
    test_image_to_pdf()
    
    print("=" * 50)
    print("All tests completed!")
    print("=" * 50)
    print()
    print("To start the application, run:")
    print("  python app.py")
    print()
    print("Then open your browser to:")
    print("  http://localhost:5000")

if __name__ == '__main__':
    main()

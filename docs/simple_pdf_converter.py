#!/usr/bin/env python3
"""
Simple HTML to PDF Converter using pdfkit
TriVenta Tech Ltd - Student Resource Platform
"""

import os
import sys
import subprocess

def install_pdfkit():
    """Install pdfkit if not available"""
    try:
        import pdfkit
        return True
    except ImportError:
        print("Installing pdfkit...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "pdfkit"])
            import pdfkit
            return True
        except Exception as e:
            print(f"Failed to install pdfkit: {e}")
            return False

def convert_html_to_pdf():
    """Convert HTML to PDF using pdfkit"""
    try:
        if not install_pdfkit():
            return False
            
        import pdfkit
        
        # File paths
        html_file = "Student_Resource_Platform_Complete_Documentation.html"
        pdf_file = "Student_Resource_Platform_Documentation.pdf"
        
        # Check if HTML file exists
        if not os.path.exists(html_file):
            print(f"❌ HTML file not found: {html_file}")
            return False
        
        print("🔄 Converting HTML to PDF using pdfkit...")
        
        # PDF options for better output
        options = {
            'page-size': 'A4',
            'margin-top': '0.75in',
            'margin-right': '0.75in',
            'margin-bottom': '0.75in',
            'margin-left': '0.75in',
            'encoding': "UTF-8",
            'no-outline': None,
            'enable-local-file-access': None
        }
        
        # Convert HTML to PDF
        pdfkit.from_file(html_file, pdf_file, options=options)
        
        print(f"✅ PDF created successfully: {pdf_file}")
        print(f"📁 Location: {os.path.abspath(pdf_file)}")
        return True
        
    except Exception as e:
        print(f"❌ Error with pdfkit: {e}")
        print("Note: pdfkit requires wkhtmltopdf to be installed")
        return False

def manual_browser_instructions():
    """Provide manual browser conversion instructions"""
    print("\n💡 Manual Browser Method (Recommended):")
    print("=" * 50)
    print("1. Open File Explorer and navigate to:")
    print(f"   {os.path.abspath('.')}")
    print("\n2. Double-click on:")
    print("   Student_Resource_Platform_Complete_Documentation.html")
    print("\n3. In the browser that opens:")
    print("   • Press Ctrl+P (or Cmd+P on Mac)")
    print("   • Change destination to 'Save as PDF'")
    print("   • Set paper size to A4")
    print("   • Set margins to Minimum")
    print("   • Enable 'Background graphics'")
    print("   • Disable 'Headers and footers'")
    print("   • Click 'Save'")
    print("   • Name it: Student_Resource_Platform_Documentation.pdf")
    print("\n4. Save the PDF in this same folder.")

if __name__ == "__main__":
    print("🏢 TriVenta Tech Ltd - PDF Generator")
    print("=" * 40)
    
    # Try pdfkit conversion
    success = convert_html_to_pdf()
    
    if not success:
        manual_browser_instructions()
        
    print("\n🎉 Your comprehensive documentation will be ready as PDF!")
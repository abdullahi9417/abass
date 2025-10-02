#!/usr/bin/env python3
"""
PDF Converter for Student Resource Platform Documentation
Converts the HTML documentation to PDF using weasyprint
"""

import os
import subprocess
import sys

def install_weasyprint():
    """Install weasyprint if not available"""
    try:
        import weasyprint
        return True
    except ImportError:
        print("Installing weasyprint...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "weasyprint"])
            import weasyprint
            return True
        except Exception as e:
            print(f"Failed to install weasyprint: {e}")
            return False

def convert_html_to_pdf():
    """Convert HTML documentation to PDF"""
    try:
        # Install weasyprint if needed
        if not install_weasyprint():
            print("❌ Could not install weasyprint. Please use browser print instead.")
            return False
        
        import weasyprint
        
        # File paths
        html_file = "Student_Resource_Platform_Complete_Documentation.html"
        pdf_file = "Student_Resource_Platform_Documentation.pdf"
        
        # Check if HTML file exists
        if not os.path.exists(html_file):
            print(f"❌ HTML file not found: {html_file}")
            return False
        
        print("🔄 Converting HTML to PDF...")
        
        # Convert HTML to PDF
        html_doc = weasyprint.HTML(filename=html_file)
        html_doc.write_pdf(pdf_file)
        
        print(f"✅ PDF created successfully: {pdf_file}")
        print(f"📁 Location: {os.path.abspath(pdf_file)}")
        return True
        
    except Exception as e:
        print(f"❌ Error converting to PDF: {e}")
        print("💡 Please use browser print (Ctrl+P) instead.")
        return False

if __name__ == "__main__":
    print("🏢 TriVenta Tech Ltd - PDF Documentation Generator")
    print("=" * 50)
    
    # Change to docs directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    
    # Convert to PDF
    success = convert_html_to_pdf()
    
    if success:
        print("\n🎉 PDF generation complete!")
        print("📖 Your comprehensive documentation is ready.")
    else:
        print("\n💡 Alternative method:")
        print("1. Open the documentation in your browser")
        print("2. Press Ctrl+P")
        print("3. Select 'Save as PDF'")
        print("4. Configure print settings and save")
#!/usr/bin/env python3
"""
PDF Documentation Generator for Student Resource Platform
Converts Markdown documentation to professional PDF format
"""

import os
import sys
from pathlib import Path
import markdown
from weasyprint import HTML, CSS
from datetime import datetime

def create_pdf_documentation():
    """Generate PDF documentation from markdown source"""
    
    # File paths
    base_dir = Path(__file__).parent
    docs_dir = base_dir / 'docs'
    markdown_file = docs_dir / 'Student_Resource_Platform_Documentation.md'
    output_file = docs_dir / 'Student_Resource_Platform_Documentation.pdf'
    
    # Ensure docs directory exists
    docs_dir.mkdir(exist_ok=True)
    
    # Read markdown content
    if not markdown_file.exists():
        print(f"Error: Markdown file not found at {markdown_file}")
        return False
    
    with open(markdown_file, 'r', encoding='utf-8') as f:
        markdown_content = f.read()
    
    # Convert markdown to HTML
    md = markdown.Markdown(extensions=[
        'toc',
        'tables',
        'fenced_code',
        'codehilite',
        'attr_list'
    ])
    
    html_content = md.convert(markdown_content)
    
    # Create professional HTML template
    html_template = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Student Resource Platform Documentation</title>
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
            
            body {{
                font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
                line-height: 1.6;
                color: #333;
                max-width: 210mm;
                margin: 0 auto;
                padding: 20mm;
                background: white;
            }}
            
            h1 {{
                color: #2c3e50;
                border-bottom: 3px solid #3498db;
                padding-bottom: 10px;
                font-size: 2.2em;
                font-weight: 700;
                margin-top: 30px;
                page-break-before: always;
            }}
            
            h1:first-of-type {{
                page-break-before: auto;
                text-align: center;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 40px 20px;
                margin: -20mm -20mm 30px -20mm;
                border-bottom: none;
                border-radius: 0;
            }}
            
            h2 {{
                color: #2c3e50;
                border-bottom: 2px solid #ecf0f1;
                padding-bottom: 8px;
                font-size: 1.6em;
                font-weight: 600;
                margin-top: 25px;
            }}
            
            h3 {{
                color: #34495e;
                font-size: 1.3em;
                font-weight: 600;
                margin-top: 20px;
            }}
            
            h4 {{
                color: #34495e;
                font-size: 1.1em;
                font-weight: 500;
                margin-top: 15px;
            }}
            
            p {{
                margin-bottom: 12px;
                text-align: justify;
            }}
            
            code {{
                background: #f8f9fa;
                padding: 2px 6px;
                border-radius: 3px;
                font-family: 'Consolas', 'Monaco', 'Courier New', monospace;
                font-size: 0.9em;
                color: #e74c3c;
            }}
            
            pre {{
                background: #2c3e50;
                color: #ecf0f1;
                padding: 15px;
                border-radius: 5px;
                overflow-x: auto;
                margin: 15px 0;
                border-left: 4px solid #3498db;
            }}
            
            pre code {{
                background: none;
                color: inherit;
                padding: 0;
            }}
            
            blockquote {{
                border-left: 4px solid #3498db;
                margin: 15px 0;
                padding: 10px 20px;
                background: #f8f9fa;
                font-style: italic;
            }}
            
            table {{
                width: 100%;
                border-collapse: collapse;
                margin: 15px 0;
                font-size: 0.9em;
            }}
            
            th, td {{
                border: 1px solid #ddd;
                padding: 8px 12px;
                text-align: left;
            }}
            
            th {{
                background: #3498db;
                color: white;
                font-weight: 600;
            }}
            
            tr:nth-child(even) {{
                background: #f8f9fa;
            }}
            
            ul, ol {{
                margin: 10px 0;
                padding-left: 30px;
            }}
            
            li {{
                margin-bottom: 5px;
            }}
            
            .company-branding {{
                text-align: center;
                color: #3498db;
                font-weight: 600;
                margin: 20px 0;
            }}
            
            .toc {{
                background: #f8f9fa;
                border: 1px solid #ddd;
                border-radius: 5px;
                padding: 20px;
                margin: 20px 0;
            }}
            
            .toc h2 {{
                margin-top: 0;
                color: #2c3e50;
                border-bottom: 1px solid #ddd;
                padding-bottom: 10px;
            }}
            
            .toc ul {{
                list-style-type: none;
                padding-left: 0;
            }}
            
            .toc ul ul {{
                padding-left: 20px;
            }}
            
            .toc a {{
                color: #3498db;
                text-decoration: none;
                font-weight: 500;
            }}
            
            .toc a:hover {{
                text-decoration: underline;
            }}
            
            .page-break {{
                page-break-before: always;
            }}
            
            .footer {{
                position: fixed;
                bottom: 20mm;
                left: 20mm;
                right: 20mm;
                text-align: center;
                font-size: 0.8em;
                color: #7f8c8d;
                border-top: 1px solid #ecf0f1;
                padding-top: 10px;
            }}
            
            .header {{
                position: fixed;
                top: 10mm;
                left: 20mm;
                right: 20mm;
                text-align: right;
                font-size: 0.8em;
                color: #7f8c8d;
            }}
            
            @page {{
                margin: 25mm;
                @bottom-center {{
                    content: "Page " counter(page) " of " counter(pages);
                    font-size: 0.8em;
                    color: #7f8c8d;
                }}
                @top-right {{
                    content: "Student Resource Platform Documentation";
                    font-size: 0.8em;
                    color: #7f8c8d;
                }}
            }}
            
            .warning {{
                background: #fff3cd;
                border: 1px solid #ffeaa7;
                border-left: 4px solid #f39c12;
                padding: 15px;
                margin: 15px 0;
                border-radius: 3px;
            }}
            
            .info {{
                background: #d1ecf1;
                border: 1px solid #bee5eb;
                border-left: 4px solid #17a2b8;
                padding: 15px;
                margin: 15px 0;
                border-radius: 3px;
            }}
            
            .success {{
                background: #d4edda;
                border: 1px solid #c3e6cb;
                border-left: 4px solid #28a745;
                padding: 15px;
                margin: 15px 0;
                border-radius: 3px;
            }}
        </style>
    </head>
    <body>
        <div class="company-branding">
            <h1>Student Resource Platform</h1>
            <h2>Complete System Documentation</h2>
            <p><strong>Developed by TriVenta Tech Ltd</strong></p>
            <p>Version 1.0 | {datetime.now().strftime('%B %d, %Y')}</p>
        </div>
        
        {html_content}
        
        <div class="page-break"></div>
        <div style="text-align: center; margin-top: 50px;">
            <h2>Document Information</h2>
            <p><strong>Company:</strong> TriVenta Tech Ltd</p>
            <p><strong>Document Version:</strong> 1.0</p>
            <p><strong>Generated:</strong> {datetime.now().strftime('%B %d, %Y at %I:%M %p')}</p>
            <p><strong>Copyright:</strong> © 2025 TriVenta Tech Ltd. All rights reserved.</p>
            <p><strong>Contact:</strong> contact@triventatech.com | +1 (555) 123-4567</p>
        </div>
    </body>
    </html>
    """
    
    # Convert HTML to PDF
    try:
        html_doc = HTML(string=html_template, base_url=str(base_dir))
        
        # Generate PDF with professional styling
        html_doc.write_pdf(
            str(output_file),
            stylesheets=[],
            presentational_hints=True,
            optimize_images=True
        )
        
        print(f"✅ PDF documentation generated successfully!")
        print(f"📄 File location: {output_file}")
        print(f"📊 File size: {output_file.stat().st_size / 1024:.1f} KB")
        
        return True
        
    except Exception as e:
        print(f"❌ Error generating PDF: {e}")
        return False

def install_requirements():
    """Install required packages for PDF generation"""
    try:
        import markdown
        import weasyprint
        print("✅ All required packages are already installed")
        return True
    except ImportError as e:
        print(f"❌ Missing required packages: {e}")
        print("📥 Installing required packages...")
        
        packages = [
            'markdown>=3.4.0',
            'weasyprint>=60.0',
            'Pygments>=2.15.0'
        ]
        
        for package in packages:
            print(f"Installing {package}...")
            os.system(f'pip install "{package}"')
        
        return True

if __name__ == "__main__":
    print("🚀 Student Resource Platform Documentation Generator")
    print("=" * 60)
    
    # Check and install requirements
    if install_requirements():
        # Generate PDF documentation
        if create_pdf_documentation():
            print("\n🎉 Documentation generation completed successfully!")
            print("📖 The PDF contains comprehensive information about:")
            print("   • System Overview and Architecture")
            print("   • Installation and Setup Guide")
            print("   • User and Administrator Guides")
            print("   • Technical Documentation")
            print("   • Troubleshooting and Support")
        else:
            print("\n❌ Documentation generation failed!")
            sys.exit(1)
    else:
        print("\n❌ Failed to install required packages!")
        sys.exit(1)
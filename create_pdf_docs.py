#!/usr/bin/env python3
"""
Simple PDF Documentation Generator for Student Resource Platform
Creates a professional PDF from markdown using reportlab
"""

import os
import re
from pathlib import Path
from datetime import datetime

def create_simple_pdf():
    """Generate PDF documentation using reportlab"""
    
    try:
        from reportlab.lib.pagesizes import letter, A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
        from reportlab.lib.colors import Color, blue, black, darkblue
        from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
    except ImportError:
        print("Installing reportlab...")
        os.system('pip install reportlab')
        from reportlab.lib.pagesizes import letter, A4
        from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
        from reportlab.lib.units import inch
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
        from reportlab.lib.colors import Color, blue, black, darkblue
        from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
    
    # File paths
    base_dir = Path(__file__).parent
    docs_dir = base_dir / 'docs'
    markdown_file = docs_dir / 'Student_Resource_Platform_Documentation.md'
    output_file = docs_dir / 'Student_Resource_Platform_Complete_Guide.pdf'
    
    # Ensure docs directory exists
    docs_dir.mkdir(exist_ok=True)
    
    # Read markdown content
    if not markdown_file.exists():
        print(f"Error: Markdown file not found at {markdown_file}")
        return False
    
    with open(markdown_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Create PDF document
    doc = SimpleDocTemplate(
        str(output_file),
        pagesize=A4,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=72
    )
    
    # Define styles
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30,
        alignment=TA_CENTER,
        textColor=darkblue,
        fontName='Helvetica-Bold'
    )
    
    subtitle_style = ParagraphStyle(
        'CustomSubtitle',
        parent=styles['Heading2'],
        fontSize=16,
        spaceAfter=20,
        alignment=TA_CENTER,
        textColor=blue,
        fontName='Helvetica-Bold'
    )
    
    heading1_style = ParagraphStyle(
        'CustomHeading1',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=12,
        spaceBefore=20,
        textColor=darkblue,
        fontName='Helvetica-Bold'
    )
    
    heading2_style = ParagraphStyle(
        'CustomHeading2',
        parent=styles['Heading2'],
        fontSize=14,
        spaceAfter=10,
        spaceBefore=15,
        textColor=darkblue,
        fontName='Helvetica-Bold'
    )
    
    heading3_style = ParagraphStyle(
        'CustomHeading3',
        parent=styles['Heading3'],
        fontSize=12,
        spaceAfter=8,
        spaceBefore=12,
        textColor=black,
        fontName='Helvetica-Bold'
    )
    
    body_style = ParagraphStyle(
        'CustomBody',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=6,
        alignment=TA_JUSTIFY,
        fontName='Helvetica'
    )
    
    code_style = ParagraphStyle(
        'CustomCode',
        parent=styles['Code'],
        fontSize=8,
        spaceAfter=6,
        fontName='Courier',
        backColor=Color(0.95, 0.95, 0.95)
    )
    
    # Story (content) list
    story = []
    
    # Title page
    story.append(Paragraph("Student Resource Platform", title_style))
    story.append(Spacer(1, 20))
    story.append(Paragraph("Complete System Documentation", subtitle_style))
    story.append(Spacer(1, 30))
    story.append(Paragraph("Developed by <b>TriVenta Tech Ltd</b>", body_style))
    story.append(Spacer(1, 10))
    story.append(Paragraph(f"Version 1.0 | {datetime.now().strftime('%B %d, %Y')}", body_style))
    story.append(Spacer(1, 50))
    
    # Company information
    company_info = """
    <b>TriVenta Tech Ltd</b><br/>
    Innovative Educational Technology Solutions<br/><br/>
    
    <b>Contact Information:</b><br/>
    Email: contact@triventatech.com<br/>
    Phone: +1 (555) 123-4567<br/>
    Web: www.triventatech.com<br/><br/>
    
    <b>Platform Features:</b><br/>
    • Centralized Resource Management<br/>
    • Student Dashboard with Announcements<br/>
    • Study Materials Upload & Download<br/>
    • External Educational Resources<br/>
    • Administrative Management Panel<br/>
    • Mobile-Responsive Design<br/>
    • Enterprise-Grade Security<br/>
    """
    
    story.append(Paragraph(company_info, body_style))
    story.append(PageBreak())
    
    # Process markdown content
    lines = content.split('\n')
    in_code_block = False
    code_content = []
    
    for line in lines:
        line = line.strip()
        
        # Skip empty lines
        if not line:
            story.append(Spacer(1, 6))
            continue
        
        # Handle code blocks
        if line.startswith('```'):
            if in_code_block:
                # End of code block
                if code_content:
                    code_text = '\\n'.join(code_content)
                    story.append(Paragraph(code_text, code_style))
                    story.append(Spacer(1, 10))
                code_content = []
                in_code_block = False
            else:
                # Start of code block
                in_code_block = True
            continue
        
        if in_code_block:
            code_content.append(line)
            continue
        
        # Handle headers
        if line.startswith('# '):
            text = line[2:].strip()
            if 'Student Resource Platform Documentation' not in text:
                story.append(PageBreak())
                story.append(Paragraph(text, heading1_style))
        elif line.startswith('## '):
            text = line[3:].strip()
            story.append(Paragraph(text, heading2_style))
        elif line.startswith('### '):
            text = line[4:].strip()
            story.append(Paragraph(text, heading3_style))
        elif line.startswith('#### '):
            text = line[5:].strip()
            story.append(Paragraph(f"<b>{text}</b>", body_style))
        
        # Handle special formatting
        elif line.startswith('**') and line.endswith('**'):
            text = line[2:-2]
            story.append(Paragraph(f"<b>{text}</b>", body_style))
        elif line.startswith('- ') or line.startswith('* '):
            text = line[2:].strip()
            story.append(Paragraph(f"• {text}", body_style))
        elif line.startswith('1. ') or re.match(r'^\d+\. ', line):
            text = re.sub(r'^\d+\. ', '', line)
            story.append(Paragraph(f"1. {text}", body_style))
        
        # Handle inline code
        elif '`' in line:
            text = line.replace('`', '<font name="Courier">')
            text = text.replace('`', '</font>')
            story.append(Paragraph(text, body_style))
        
        # Regular paragraphs
        elif line and not line.startswith('#') and not line.startswith('-'):
            # Clean up markdown formatting
            text = line.replace('**', '<b>').replace('**', '</b>')
            text = text.replace('*', '<i>').replace('*', '</i>')
            story.append(Paragraph(text, body_style))
    
    # Add final page with document info
    story.append(PageBreak())
    story.append(Paragraph("Document Information", heading1_style))
    story.append(Spacer(1, 20))
    
    doc_info = f"""
    <b>Document Title:</b> Student Resource Platform - Complete System Documentation<br/>
    <b>Version:</b> 1.0<br/>
    <b>Generated:</b> {datetime.now().strftime('%B %d, %Y at %I:%M %p')}<br/>
    <b>Company:</b> TriVenta Tech Ltd<br/>
    <b>Author:</b> TriVenta Tech Documentation Team<br/><br/>
    
    <b>Platform Overview:</b><br/>
    This comprehensive documentation covers the Student Resource Platform, 
    a web-based educational management system built with Django 4.2.7 and Python 3.13.7. 
    The platform provides centralized access to academic resources, announcements, 
    and external educational links.<br/><br/>
    
    <b>Key Features Documented:</b><br/>
    • Complete installation and setup procedures<br/>
    • User and administrator guides<br/>
    • Technical architecture documentation<br/>
    • Security features and best practices<br/>
    • Maintenance and troubleshooting guides<br/>
    • API reference and database schema<br/><br/>
    
    <b>Support:</b><br/>
    For technical support or questions about this documentation, 
    please contact TriVenta Tech Ltd at support@triventatech.com<br/><br/>
    
    <b>Copyright Notice:</b><br/>
    © 2025 TriVenta Tech Ltd. All rights reserved. This documentation is proprietary 
    and confidential. Unauthorized reproduction or distribution is prohibited.
    """
    
    story.append(Paragraph(doc_info, body_style))
    
    # Build PDF
    doc.build(story)
    
    print(f"✅ PDF documentation generated successfully!")
    print(f"📄 File location: {output_file}")
    print(f"📊 File size: {output_file.stat().st_size / 1024:.1f} KB")
    
    return True

if __name__ == "__main__":
    print("🚀 Student Resource Platform PDF Generator")
    print("=" * 50)
    
    try:
        if create_simple_pdf():
            print("\n🎉 PDF documentation created successfully!")
            print("📚 The PDF includes:")
            print("   • Executive Summary")
            print("   • Technical Architecture")
            print("   • Installation Guide")
            print("   • User & Admin Guides")
            print("   • Security Documentation")
            print("   • Troubleshooting Guide")
            print("   • TriVenta Tech Contact Info")
        else:
            print("\n❌ PDF generation failed!")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("💡 Try running: pip install reportlab")
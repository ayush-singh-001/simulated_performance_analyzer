import markdown2
from weasyprint import HTML, CSS
from weasyprint.text.fonts import FontConfiguration

# Read markdown file
with open('reflection.md', 'r') as f:
    md_content = f.read()

# Convert to HTML
html_content = markdown2.markdown(md_content)

# Create styled HTML document
styled_html = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <style>
        body {{
            font-family: Arial, sans-serif;
            line-height: 1.6;
            margin: 40px;
            max-width: 800px;
        }}
        h1 {{
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #34495e;
            margin-top: 25px;
        }}
        p {{
            text-align: justify;
            margin-bottom: 12px;
        }}
        ul {{
            margin-left: 20px;
        }}
        strong {{
            color: #2980b9;
        }}
    </style>
</head>
<body>
    {html_content}
</body>
</html>
"""

# Convert to PDF
font_config = FontConfiguration()
HTML(string=styled_html).write_pdf('io_strategy_analysis.pdf', font_config=font_config)

print("PDF generated successfully: io_strategy_analysis.pdf")

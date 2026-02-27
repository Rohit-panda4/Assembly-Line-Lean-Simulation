
import markdown
import os

# Create a public directory if it doesn't exist
if not os.path.exists('public'):
    os.makedirs('public')

# Read the markdown file
with open('docs/project_report.md', 'r') as f:
    text = f.read()

# Convert markdown to html
html = markdown.markdown(text)

# Create a simple html template
html_template = f"""
<!DOCTYPE html>
<html>
<head>
<title>Project Report</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/water.css@2/out/water.css">
</head>
<body>
{html}
</body>
</html>
"""

# Write the html to a file
with open('public/index.html', 'w') as f:
    f.write(html_template)

print("Successfully converted project_report.md to public/index.html")

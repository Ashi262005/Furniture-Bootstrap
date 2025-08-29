import os
import re

# Get all HTML files in the directory
html_files = ['living.html', 'bedroom.html', 'table.html', 'chairs.html', 'sofas.html', 'categeries.html', 'about.html', 'contact.html']

for filename in html_files:
    filepath = f"d:\\My projects\\Bootsrap\\Furniture-Bootstrap\\{filename}"
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Replace /image/ with image/
        content = content.replace('"/image/', '"image/')
        content = content.replace("'/image/", "'image/")
        
        with open(filepath, 'w', encoding='utf-8') as file:
            file.write(content)
        
        print(f"Fixed {filename}")
    else:
        print(f"File not found: {filename}")
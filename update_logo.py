import glob
import re

img_tag = '<img src="/images/logo.png" alt="Герб Фролово" style="width: 32px; height: 32px; object-fit: contain;" />'

for file in glob.glob('*.html'):
    with open(file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    new_content = re.sub(r'(<a href="/" class="logo">\s*)<svg.*?</svg>', r'\g<1>' + img_tag, content, flags=re.DOTALL)
    
    if new_content != content:
        with open(file, 'w', encoding='utf-8') as f:
            f.write(new_content)

print('Updated logo in HTML files.')

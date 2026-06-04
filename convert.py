import re

with open('c:/Users/Test/Desktop/p/template.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Extract links and styles from head
head_match = re.search(r'<head>(.*?)</head>', content, re.DOTALL | re.IGNORECASE)
head_content = head_match.group(1) if head_match else ''

# Remove schema scripts
head_content = re.sub(r'<script type="application/ld\+json">.*?</script>', '', head_content, flags=re.DOTALL | re.IGNORECASE)

# Remove ALL meta, title, canonical link tags completely
head_content = re.sub(r'<meta[^>]*>', '', head_content, flags=re.IGNORECASE)
head_content = re.sub(r'<title>.*?</title>', '', head_content, flags=re.IGNORECASE | re.DOTALL)
head_content = re.sub(r'<link rel="canonical"[^>]*>', '', head_content, flags=re.IGNORECASE)
head_content = re.sub(r'<!-- Advanced SEO \(PRO USERS\) -->', '', head_content, flags=re.IGNORECASE)
head_content = re.sub(r'<!-- Advanced JSON-LD Schema \(PRO USERS\) -->', '', head_content, flags=re.IGNORECASE)

# Extract body content
body_match = re.search(r'<body[^>]*>(.*?)</body>', content, re.DOTALL | re.IGNORECASE)
body_content = body_match.group(1) if body_match else ''

css_to_add = '''
<style>
    /* Scoped container for Nicepage HTML Block */
    .ragad-portfolio-wrapper {
        min-height: 100vh;
        margin: 0;
        padding: 0;
        font-family: 'GE-SS-Two', sans-serif;
        position: relative;
        overflow-x: hidden;
        background-color: var(--background-color, #F3F3F3);
    }
    
    /* Ensure the fixed background is constrained if needed, though position:fixed behaves relative to viewport */
    .ragad-portfolio-wrapper .image-background {
        position: fixed;
        top: -20px;
        left: -20px;
        width: calc(100vw + 40px);
        height: calc(100vh + 40px);
        z-index: -1;
        background-image: url('https://www.linkin1.com/linkinbio/uploads/1402/background-image/bg_69188e1721e541.02360395.webp');
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
</style>
'''

final_content = head_content + '\n' + css_to_add + '\n<div class="ragad-portfolio-wrapper" dir="rtl" lang="ar">\n' + body_content + '\n</div>\n'

# Cleanup empty lines in head
final_content = '\n'.join([line for line in final_content.split('\n') if line.strip() != ''])

with open('c:/Users/Test/Desktop/p/nicepage-ragad-portfolio.html', 'w', encoding='utf-8') as f:
    f.write(final_content)
print('Conversion successful!')

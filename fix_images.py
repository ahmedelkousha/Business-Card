import re

with open('c:/Users/Test/Desktop/p/nicepage-ragad-portfolio.html', 'r', encoding='utf-8') as f:
    text = f.read()

def fix_img(match):
    img_tag = match.group(0)
    data_src_match = re.search(r'data-src="([^"]+)"', img_tag)
    if data_src_match:
        real_src = data_src_match.group(1)
        # Replace the dummy src with the real src
        img_tag = re.sub(r'src="[^"]+"', f'src="{real_src}"', img_tag)
        # remove skeleton classes
        img_tag = img_tag.replace(' lazy-image', '')
        img_tag = img_tag.replace(' skeleton', '')
        img_tag = img_tag.replace(' profile-picture-lazy', '')
    return img_tag

text = re.sub(r'<img[^>]+>', fix_img, text)

def fix_bg(match):
    tag = match.group(0)
    data_src_match = re.search(r'data-src="([^"]+)"', tag)
    if data_src_match:
        real_src = data_src_match.group(1)
        if 'style="' in tag:
            tag = re.sub(r'style="([^"]*)"', f'style="\\1 background-image: url({real_src});"', tag)
        else:
            tag = tag.replace('>', f' style="background-image: url({real_src});">')
    return tag

text = re.sub(r'<div[^>]+lazy-bg[^>]+>', fix_bg, text)

with open('c:/Users/Test/Desktop/p/nicepage-ragad-portfolio.html', 'w', encoding='utf-8') as f:
    f.write(text)
print('Fixed lazy-loaded images.')

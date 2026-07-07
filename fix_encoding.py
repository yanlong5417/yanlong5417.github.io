# -*- coding: utf-8 -*-
import sys, re
sys.stdout.reconfigure(encoding='utf-8')

with open(r'C:\Users\quand\Documents\个人网站\index.html', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace(
    '<span class="edu-degree">\u975e\u5168\u65e5\u5236\u6210\u4eba\u672c\u79d1\u5b66\u5386</span>',
    ''
)
content = content.replace(
    '<span class="edu-degree">\u5168\u65e5\u5236\u5927\u4e13\u5b66\u5386</span>',
    ''
)

with open(r'C:\Users\quand\Documents\个人网站\index.html', 'w', encoding='utf-8') as f:
    f.write(content)

with open(r'C:\Users\quand\Documents\个人网站\css\style.css', 'r', encoding='utf-8') as f:
    css = f.read()

css = re.sub(r'\.edu-degree\s*\{[^}]*\}', '', css)

with open(r'C:\Users\quand\Documents\个人网站\css\style.css', 'w', encoding='utf-8') as f:
    f.write(css)

print('Files fixed successfully!')

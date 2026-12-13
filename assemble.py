from pathlib import Path
p = Path(__file__).resolve().parent
html = (p / 'template.html').read_text(encoding='utf-8')
assert html.count('__DATA__') == 1
(p / 'index.html').write_text(html.replace('__DATA__', (p / 'model.json').read_text(encoding='utf-8').replace('</', '<\\/')), encoding='utf-8')

"""Gera index.html (arquivo único, pronto pra mandar ao cliente) a partir de src/template.html + assets/carro.jpg."""
import base64, pathlib
here = pathlib.Path(__file__).parent
img = base64.b64encode((here / 'assets/carro.jpg').read_bytes()).decode()
html = (here / 'src/template.html').read_text(encoding='utf-8').replace('__IMG__', 'data:image/jpeg;base64,' + img)
(here / 'index.html').write_text(html, encoding='utf-8')
print('index.html', len(html) // 1024, 'KB')

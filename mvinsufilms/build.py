"""Gera index.html (arquivo único) a partir de src/template.html + assets/.

- Embute a foto e as máscaras dos vidros (geradas por tools/mascaras.py).
- Escreve no HTML as amostras de película e o estado inicial do laudo, para a página
  ficar completa mesmo antes do JavaScript rodar.
"""
import base64, json, pathlib, html, urllib.parse

here = pathlib.Path(__file__).parent
A = here / 'assets'

def data_uri(path, mime):
    return f'data:{mime};base64,' + base64.b64encode(path.read_bytes()).decode()

FILMS = [
    {'n': 'Sem película', 's': 'sem película', 't': 100},
    {'n': 'Incolor', 's': 'nano cerâmica incolor 90%', 't': 90},
    {'n': 'Cerâmica', 's': 'nano cerâmica 70%', 't': 70},
    {'n': 'Fumê', 's': 'fumê 50%', 't': 50},
    {'n': 'Fumê', 's': 'fumê 35%', 't': 35},
    {'n': 'Fumê', 's': 'fumê 20%', 't': 20},
    {'n': 'Limo', 's': 'fumê 5% (limo)', 't': 5},
]
START = {'w': 0, 'f': 1, 'r': 4, 'glass': 85}
MIN = {'w': 70, 'f': 70, 'r': 28}
WA = '5500000000000'  # PENDENTE: WhatsApp real da loja

def swatches(zone):
    out = []
    for i, f in enumerate(FILMS):
        checked = ' checked' if i == START[zone] else ''
        o = (1 - f['t'] / 100) * .96
        pct = '—' if f['t'] == 100 else f"{f['t']}%"
        out.append(
            f'<label><input type="radio" name="film-{zone}" value="{i}"{checked} aria-label="{html.escape(f["s"])}">'
            f'<span class="chip" aria-hidden="true"><span class="swatch" style="--o:{o:.2f}">MV</span>'
            f'<b>{pct}</b><em>{html.escape(f["n"])}</em></span></label>')
    return ''.join(out)

def totals():
    g = START['glass'] / 100
    return {z: int(g * FILMS[START[z]]['t'] + .5) for z in 'wfr'}

def message():
    T = totals()
    parts = []
    if FILMS[START['w']]['t'] < 100:
        parts.append(f"para-brisa com {FILMS[START['w']]['s']} ({T['w']}% no total)")
    parts.append(f"dianteiros com {FILMS[START['f']]['s']} ({T['f']}% no total)")
    parts.append(f"traseiros com {FILMS[START['r']]['s']} ({T['r']}% no total)")
    return 'Olá! Quero um orçamento de insulfilm.\nSimulei no site: ' + ', '.join(parts[:-1]) + ' e ' + parts[-1] + '.\nMeu carro é: '

boxes = json.loads((A / 'masks.json').read_text())
T = totals()
h = (here / 'src/template.html').read_text(encoding='utf-8')
rep = {
    '__IMG__': data_uri(A / 'carro.jpg', 'image/jpeg'),
    '__FILMS__': json.dumps({'films': FILMS, 'start': START, 'min': MIN, 'wa': WA}, ensure_ascii=False),
    '__WA_SIMPLE__': f'https://wa.me/{WA}?text=' + urllib.parse.quote('Olá! Quero um orçamento de insulfilm.'),
    '__WA_COMBO__': f'https://wa.me/{WA}?text=' + urllib.parse.quote(message()),
}
for z in 'wfr':
    x0, y0, x1, y1 = boxes[z]
    rep[f'__MASK_{z}__'] = data_uri(A / f'mask-{z}.png', 'image/png')
    rep[f'__BOX_{z}__'] = f'x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}"'
    rep[f'__SW_{z}__'] = swatches(z)
    ok = T[z] >= MIN[z]
    rep[f'__T_{z}__'] = f'{T[z]}%'
    rep[f'__ST_{z}__'] = f'<span class="stamp {"ok" if ok else "no"}">{"Aprovado" if ok else "Reprovado"}</span>'
    rep[f'__ZC_{z}__'] = f"{START['glass']}% × {FILMS[START[z]]['t']}%, mín. {MIN[z]}%"
rep['__EQ_G__'] = f"{START['glass']}%"
rep['__EQ_P__'] = f"{FILMS[START['f']]['t']}%"
rep['__EQ_R__'] = f"{T['f']}%"
for k, v in rep.items():
    assert k in h, k
    h = h.replace(k, v)
assert '__' not in h.replace('__proto__', ''), [l for l in h.splitlines() if '__' in l][:3]
(here / 'index.html').write_text(h, encoding='utf-8')
print('index.html', len(h) // 1024, 'KB')

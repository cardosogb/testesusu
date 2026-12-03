# Design: MVINSUFILMS

Mundo: documentação do carro em dia (placa Mercosul + laudo de vistoria). Fonte de verdade: `mvinsufilms/src/template.html`.

## Cores
| Papel | Valor | Uso |
| --- | --- | --- |
| Fundo | `#EEF1F3` | branco frio de placa |
| Papel | `#FFFFFF` | laudo, fecho |
| Tinta | `#14171A` | texto, caracteres estampados |
| Azul Mercosul | `#1B3A8C` / `#122A68` | faixa (nav), CTA, seção "a conta", topo das placas |
| Película | `#12171C` | só onde há película: seção "como funciona", amostras, vidros |
| Aprovado / Reprovado | `#1C7F45` / `#C62F25` | só nos carimbos e no resumo do laudo |

## Tipografia
Barlow Condensed 600–800 em caixa alta para títulos, números e carimbos (números tabulares); Barlow 400–700 para texto.

## Componentes
- **Placa** (`<symbol id="plate">`): 400×130, faixa azul com o nome da loja, caracteres estampados. Usada na foto e no fecho.
- **Amostra**: "MV" impresso por baixo e película por cima com a opacidade real; a selecionada sobe e ganha contorno azul.
- **Laudo**: cabeçalho azul, linhas por vidro com conta, número grande e carimbo girado -4°.
- Cantos de 3–6 px; sombra só no laudo e na placa grande.

## Movimento
Um momento autoral: na abertura a película é aplicada (vidros escurecem, contorno pisca, carimbos batem). Na interação: dígitos trocam por cross-fade, linha alterada fica amarela e desbota. Saída `cubic-bezier(.16,1,.3,1)`. Tudo desligado com "reduzir movimento".

# MVINSUFILMS: landing de demonstração

- `index.html`: a página final, em **arquivo único** (foto embutida). É este que vai para o cliente ou para a hospedagem.
- `src/template.html`: o código-fonte (edite aqui). `assets/carro.jpg`: a foto.
- `python3 build.py`: gera `index.html` (embute foto, máscaras dos vidros, amostras e estado inicial).
- `python3 tools/mascaras.py`: recorta os vidros da foto (`assets/mask-*.png`). Só precisa rodar de novo se trocar a foto, ajustando as regiões no topo do script.
- `original.html`: versão recebida, guardada para comparação.

## Conceito

A página é a "papelada do carro em dia": faixa azul de placa Mercosul, caracteres estampados e um
**laudo de transparência** com carimbos de aprovado/reprovado. O simulador fica na primeira dobra:
você escolhe a película da frente e de trás no mostruário, ela é aplicada nos vidros da foto e o laudo
faz a conta da blitz (vidro de fábrica × película). O botão de orçamento abre o WhatsApp **já com a
combinação escolhida** escrita na mensagem.

Seções: simulador e laudo → a conta do medidor (ligada ao simulador) e os mínimos por vidro → benefícios
→ como funciona → dúvidas → fecho com a placa (clicável). No celular, uma barra fixa de orçamento aparece
depois do laudo.

## Como a película é simulada

Cada vidro (para-brisa, dianteiros, traseiros) tem uma máscara recortada da própria foto: dentro de uma região
desenhada à mão, os pixels pouco saturados (vidro) entram e a carroceria azul e o retrovisor ficam de fora.
A película multiplica a luz do vidro pela transmitância escolhida, então reflexos e interior continuam
aparecendo através dela, como numa película de verdade. Ao trocar, um brilho atravessa o vidro (o rodo).

Enquanto o WhatsApp for o fictício, os botões de orçamento abrem uma janela com a mensagem pronta (com botão
de copiar) em vez de mandar para um número que não existe. Com o número real, abrem o WhatsApp direto.

## Pendências antes de publicar de verdade

- Trocar o WhatsApp fictício `5500000000000` (constante `WA` em `build.py`) e rodar `python3 build.py`.
- Conteúdo de exemplo para validar com a loja: passos do "como funciona" (medição antes/depois, ambiente
  fechado), remoção de película antiga, opção "incolor 90%".
- Conferir com a legislação vigente: limites (70/70/28/28), "infração grave, 5 pontos, retenção"
  (CTB art. 230, XVI) e as resoluções citadas.
- A placa `MVF1L70` e a foto do carro são ilustrativas.

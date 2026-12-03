# MVINSUFILMS: landing demonstrativa

- `index.html`: página final, **arquivo único** (foto embutida). É este que vai para o cliente.
- `src/template.html`: código-fonte (edite aqui). `assets/carro.jpg`: a foto.
- `python3 build.py`: gera `index.html` a partir dos dois acima.
- `original.html`: versão recebida, guardada para comparação.

Pendente: trocar o WhatsApp fictício `5500000000000` (procure `PENDENTE` no template).

## O que mudou em relação ao original

- **Simulador corrigido:** a lei mede vidro + película juntos. Antes, "Nano cerâmica 70%" aparecia como
  permitida na frente; com um vidro de fábrica de 85% o conjunto dá ~60%, que reprova. Agora o simulador
  multiplica película × vidro (controle deslizante, estimativa), mostra o % final de cada vidro e escolhe
  película separada para frente e para trás. O para-brisa não é mais escurecido.
- Controles viraram rádios nativos (setas do teclado funcionam), resultado com `aria-live`, e no celular
  o resultado fica logo abaixo da foto.
- Botões: o hover deixava o botão preto sobre fundo preto (menu e rodapé); corrigido. Toque com leve
  "aperto", hover só em dispositivos com mouse.
- Laranja do título ajustado para contraste em fundo claro; números tabulares; seleção de texto na cor
  da marca; favicon "MV" no lugar do emoji; link de pular para o simulador; meta description.
- A foto era embutida e usada duas vezes; continua embutida uma só vez. Animação do hero pausa fora da
  tela e respeita "reduzir movimento".

<div align="center">

[![ArestaCAD Logo](https://github.com/user-attachments/assets/39a358cf-11ed-4b81-9aa5-e7d391a20d20)](https://ukazxda.github.io/ukazxda/dev/ArestaCAD/ArestaCAD-v1.0.0.html)

### [Testar](https://ukazxda.github.io/ukazxda/projects/arestacad/index.html)

### Modelagem 3D paramétrica para projetos e impressão 3D

[![Licença: GPL v3](https://img.shields.io/badge/Licen%C3%A7a-GPLv3-blue.svg)](LICENSE)
[![Versão](https://img.shields.io/badge/vers%C3%A3o-v1.0.0-green.svg)](https://github.com/UKAzXDA/ArestaCAD/releases/latest)
[![GitHub Pages](https://img.shields.io/badge/demo-GitHub%20Pages-orange.svg)](https://ukazxda.github.io/ArestaCAD/)

**ArestaCAD** é um aplicativo web de modelagem 3D criado para gerar peças paramétricas, mecanismos e componentes voltados à impressão 3D.

![Preview do ArestaCAD](https://github.com/user-attachments/assets/1689625b-9393-4bf6-a50a-6e3591c668e5)

</div>

---

## ✨ Recursos

- 🧩 **Modelagem paramétrica:** ajuste dimensões e propriedades dos objetos em tempo real.
- ⚙️ **Geradores de peças:** engrenagens, rolamentos, polias, mecanismos, parafusos, porcas e outros componentes.
- 🧱 **Formas 3D:** caixas, cilindros, esferas, cones, toros, tubos, textos e geometrias personalizadas.
- ✂️ **Ferramentas de edição:** mover, girar, alinhar, espelhar, agrupar, cortar e duplicar.
- 💾 **Exportação:** salve e exporte projetos em formatos compatíveis com impressão 3D e edição.
- 🌐 **Execução no navegador:** rode direto na web sem precisar instalar nada.
- 🇧🇷 **Interface em português:** experiência completa em português do Brasil.

## 🛠️ Tecnologias

- **HTML5**, **CSS3** e **JavaScript**
- **WebGL** e **Three.js**
- **GitHub Pages** e **GitHub Actions**

## 🤖 Ferramentas de IA utilizadas

- **Gemini** (versão gratuita dos modelos)
- **Claude** (versão gratuita dos modelos)

# 🚀 Changelog — ArestaCAD (`v1.0.0` → `v1.3.8`)

---

## ✨ Contorno Limpo para Modelos Complexos (CSG)
* 📐 **Algoritmo de arestas sem *T-junctions* (`buildCleanEdgesGeometry`):** Modelos agrupados, cortados, com interseção ou importados (`custom`) agora subdividem arestas colineares nos pontos exatos de interseção, descartam divisões internas entre faces coplanares e mesclam segmentos contínuos, exibindo apenas o contorno real da geometria.
* 🎯 **Contorno de seleção rente ao modelo:** Adicionado `polygonOffset` ao material sólido e removido o fator de escala `1.002` na linha azul de seleção, evitando afastamento nas quinas e *z-fighting*.

---

## 🛠️ Correções de Bugs e Estabilidade
* 🔒 **Proteção de objetos bloqueados (`locked`):** Objetos bloqueados agora são protegidos contra exclusão (`Delete`), agrupamento, interseção, mudança de cor, alternância Sólido/Orifício, edição de dimensões/posição/rotação, movimentação por setas e geração de passos vazios no histórico de Desfazer. O ícone de cadeado e os campos do inspetor também refletem visualmente o estado bloqueado.
* ↩️ **Desfazer (`Ctrl+Z`) em parâmetros de formas:** Ajustes nos sliders paramétricos (*Raio*, *Etapas*, *Lados*, *Chanfro*, *Pontas*, *Geradores*) e no texto 3D agora entram no histórico de Desfazer/Refazer.
* 🪟 **Isolamento de modais e tela de Projetos:** Atalhos do editor 3D não disparam mais por trás de modais abertos ou do painel **Projetos**; `Esc` e clique no fundo escuro fecham modais abertos, e `Enter` confirma nos modais de **Configurações**, **Minhas criações** e no título do projeto.
* 🧹 **Limpeza de estado ao trocar de projeto:** Abrir ou criar um novo projeto limpa notas, régua, ferramenta de corte (`cutState`) e desativa modos pendentes (*Alinhar*, *Espelhar*, *Origem do modelo*, *Ímã*).
* ✂️ **Ferramenta Cortar e HUD:** Cancelar o corte restaura imediatamente as pílulas de dimensão (`X/Y/Z`); o corte também é cancelado automaticamente se o objeto for bloqueado na lista.
* 🧭 **Modos Alinhar e Espelhar:** Desativam o modo **Origem do modelo** ao serem ativados para que os controles apareçam corretamente no espaço global, limpando também o estado de repetição (`repeatState`).
* 💾 **Importação, Exportação e Armazenamento:**
  * Proteção contra `.STL` vazio (evitando `NaN` na caixa delimitadora).
  * Fallback de proporção ao importar `.SVG` que define apenas `viewBox` sem `width`/`height`.
  * Restauração do tamanho da mesa (`gridW × gridH`) ao importar projetos `.JSON`.
  * Garantia de visibilidade ao colar objetos (`Ctrl+V`) e sincronização da lista **Objetos** ao clicar em **Mostrar todos** (`Ctrl+Shift+H`).
  * Limite de **120 cópias** na matriz linear para evitar travamentos do navegador.
  * Fallback de cota do `localStorage` (remove miniaturas antigas antes de descartar o projeto atual) e fallback `document.execCommand('copy')` ao copiar chave Pix ou e-mail.
* ⚡ **Desempenho e Toque:** Liberação de textura/geometria da GPU ao reconstruir o plano de trabalho e a régua, remoção de listener duplicado no botão Home da câmera, sincronização dos valores atuais da mesa ao abrir **Configurações**, prevenção de disparo do Ímã com `Alt+I` e suporte a `pointercapture`/`pointercancel` no Rabisco e ViewCube.

---

## 🧩 Booleana de Interseção, Empilhar e Pré-checagem de Impressão
* 🔗 **Interseção booleana (CSG):** Novo botão na barra superior para manter apenas o volume em comum entre sólidos selecionados.
* 📚 **Empilhar (`T`):** Empilha objetos selecionados um sobre o outro alinhados pelo centro.
* 🕸️ **Modo Aramado / Wireframe (`V`):** Alterna visualização em malha aramada na barra lateral esquerda.
* 🖨️ **Exportação aprimorada:** Estimativa de peso em **PLA (`g`)**, aviso quando há sólidos flutuando acima de `Z = 0` ou fora da mesa e botão rápido **Apoiar no plano**.

---

## 🎨 Importação de SVG, Matriz e Renomeação
* 🖼️ **Importar `.SVG` como 3D:** Converte arquivos vetoriais `.SVG` diretamente em sólidos 3D extrudados.
* 🔢 **Matriz Linear / Circular:** Gera grades (`X × Y × Z`) ou anéis radiais com opção de rotação acompanhando o círculo.
* ✏️ **Renomeação inline:** Duplo clique no título do inspetor ou no nome dentro do painel **Objetos** para renomear peças.

---

## 👁️ Outliner, Raio-X, Precisão e Correção STL/OBJ
* 📋 **Painel Objetos (Outliner):** Lista flutuante com busca visual, seleção, bloqueio e visibilidade individual por item.
* 🩻 **Modo Raio-X (`X`):** Deixa sólidos semitransparentes para visualizar furos internos antes de agrupar.
* 📍 **Posição (`X / Y / Z`), Centralizar e Trava de Proporção:** Edição numérica exata de coordenadas no inspetor e escala proporcional travada.
* 📦 **Exportação `.STL` / `.OBJ` corrigida:** Correção na ordem dos vértices (*winding order*) de peças espelhadas (evitando normais invertidas no fatiador), estatísticas do modelo e opção **Exportar apenas formas selecionadas**.
* ⌨️ **Novos atalhos:** `Ctrl+A` (selecionar tudo), `Ctrl+H` (ocultar), `Ctrl+Shift+H` (mostrar todos), `X` (Raio-X) e `Esc`.

## 📄 Licença

Este projeto é distribuído sob a licença **GNU General Public License v3.0**. Veja o arquivo [LICENSE](LICENSE) para conferir os termos completos.

---

<div align="center">

Desenvolvido por **[@UKAzXDA](https://github.com/UKAzXDA)** 💚

</div>

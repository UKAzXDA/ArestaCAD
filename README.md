&lt;div align=&quot;center&quot;&gt;

[ArestaCAD Logo](https://www.google.com/search?q=https%3A%2F%2Fukazxda.github.io%2Fukazxda%2Fprojects%2Farestacad%2Findex.html)

# ArestaCAD

### Modelagem 3D paramétrica para projetos mecânicos e impressão 3D

[Licença](https://www.google.com/search?q=LICENSE)
[Versão](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FUKAzXDA%2FArestaCAD%2Freleases)
[Uso](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FUKAzXDA%2FArestaCAD%2Freleases)
[GitHub Pages](https://www.google.com/search?q=https%3A%2F%2Fukazxda.github.io%2Fukazxda%2Fprojects%2Farestacad%2Findex.html)

<br>

[🚀 Abrir ArestaCAD Online](https://www.google.com/search?q=https%3A%2F%2Fukazxda.github.io%2Fukazxda%2Fprojects%2Farestacad%2Findex.html) · [📦 Baixar Versão Offline](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FUKAzXDA%2FArestaCAD%2Freleases) · [📄 Ler Licença](https://www.google.com/search?q=LICENSE)

<br>



&lt;/div&gt;

## 📌 Sobre o Projeto

O **ArestaCAD** é um aplicativo web de modelagem 3D paramétrica desenvolvido em Português do Brasil para criar peças técnicas, engrenagens, mecanismos articulados e componentes prontos para **impressão 3D FDM**.

Distribuído em um **único arquivo HTML autossuficiente**, o software dispensa instalações complexas, servidores externos ou assinaturas: roda diretamente no navegador (Desktop, tablet ou celular) e funciona **100% offline**.

## ✨ Principais Recursos

### 🧩 Catálogo de Formas e Modelagem Paramétrica
- **18 formas básicas e especiais:** Caixa (com chanfro/raio configurável), Cilindro, Esfera, Cone, Pirâmide, Telhado, Cunha, Telhado Redondo, Polígono (3 a 12 lados), Toro, Tubo, Estrela (4 a 12 pontas) e Coração.
- **Formas Vazias (Orifícios):** Caixa, Cilindro e Esfera vazios prontos para corte, além da possibilidade de converter qualquer sólido em **Orifício** com 1 clique.
- **Texto 3D e Rabisco:** extrusão de textos personalizados em 3D e lousa de desenho livre 2D (*Rabisco*) convertida automaticamente em sólido 3D.

### ⚙️ Motor Booleano CSG e Ferramentas de Precisão
- **Operações Booleanas Conformes:** agrupe sólidos e corte orifícios (`Ctrl+G`), desagrupe para editar (`Ctrl+Shift+G`) ou calcule a **interseção booleana** mantendo apenas o volume em comum. Motor próprio com aceleração BVH e resolução de *T-junctions*.
- **Corte por Plano (`K`):** fatiamento interativo nos eixos X, Y ou Z com controle deslizante em tempo real e separação opcional entre as partes.
- **Otimizador de Malha (`Shift+O`):** unificação coplanar **100% sem perdas** para reduzir triângulos desnecessários ou simplificação inteligente via QEM (*Quadric Error Metrics*).
- **Transformações Precisas:** arraste no plano XY, elevação no eixo Z, redimensionamento com trava proporcional, *Gimbal* 3D com transferidor visual (`Shift` trava em 45°; passos configuráveis de 1° a 90°) e valores editáveis diretamente no HUD.
- **Posicionamento e Repetição:** Ímã face-a-face (`I` — modos Forma, Plano de trabalho e Face), Guias de alinhamento, Alinhar (`L`), Espelhar (`M`), Empilhar (`T`), Apoiar no plano (`D`), Origem Local (`O`), Duplicar Inteligente (`Ctrl+D`) e **Matriz Linear / Circular** (até 120 cópias).

### 🖥️ Viewport, Inspeção e Organização
- **Navegação 3D Completa:** *ViewCube* interativo (faces, arestas e cantos), alternância entre câmera Perspectiva e Ortogonal, suporte a gestos *touch* (pinça com 2 dedos para zoom e *pan*).
- **Modos de Visualização e Medição:** Raio-X (`X`), Aramado/*Wireframe* (`V`), Régua 3D (`R`), Notas 3D (`N`) e Lista de Objetos (*Outliner*) para renomear, ocultar ou bloquear peças.
- **Mesa de Trabalho Configurável:** grade com *snap* ajustável (`0,01 mm` a `5,0 mm`) e tamanho de mesa configurável de `50×50 mm` até `600×600 mm` (padrão `200×200 mm`).
- **Painel de Projetos e Biblioteca Pessoal:** salvamento automático opcional no navegador (`localStorage`, até 24 projetos com miniatura) e biblioteca reutilizável **Minhas criações**.

## ⚙️ Geradores Mecânicos Paramétricos (27 Modelos)

Todos os geradores produzem malhas fechadas (*watertight*) apoiadas em `Z = 0`, com **folga de impressão configurável** (padrão `0,2 mm`, roscas `0,3 mm`), passo ajustável e geometrias otimizadas para impressão FDM sem suportes (flancos a 45° e furos *teardrop*).

| Categoria | Geradores Disponíveis |
| :--- | :--- |
| **Fixação e Roscas** | Parafuso, Parafuso Métrico (M3–M12 Allen/Sextavado), Porca, Porca Borboleta, Manípulo Roscado, Espaçador Hexagonal, Fuso Trapezoidal T8, Porca T8, Pote Roscado e Tampa Roscada |
| **Engrenagens e Transmissão** | Engrenagem Reta, Engrenagem Suave, Engrenagem Involuta (módulo e ângulo de pressão), Cremalheira, Cremalheira Involuta, Conjunto Planetário (sol/planetas/coroa), Engrenagem Helicoidal / Espinha de Peixe, Engrenagem Cônica, Sem-fim, Coroa Interna, Roda Dentada, Corrente Articulada (*print-in-place*), Redutor Cicloidal e Catraca com Lingueta |
| **Polias, Eixos, Rolamentos e Perfis** | Polia GT2, Roldana em V, Eixo Escalonado, Eixo Estriado, Came, Rolamento (*print-in-place*), Rolamento Linear, Rolamento Axial (*print-in-place*), Rótula Articulada (*print-in-place*), Botão Serrilhado e Perfil Estrutural 2020 |
| **Suportes NEMA 17** | Suporte NEMA L, Suporte NEMA Tensor, Suporte NEMA U e Placa NEMA 2020 |
| **Molas e Fluidos** | Mola Helicoidal, Mola Espiral, Mola Cônica, Mola Serpentina Plana, Hélice e Rotor Centrífugo |

## 📦 Importação, Exportação e Impressão 3D

- **Importação:** `.STL` (binário e ASCII), `.SVG` (vetores 2D convertidos em sólidos 3D extrudados) e `.JSON` (projetos editáveis do ArestaCAD).
- **Exportação:** `.STL` binário (pronto para Cura, PrusaSlicer, OrcaSlicer e Bambu Studio), `.OBJ` e `.JSON`, com opção de exportar apenas os sólidos selecionados.
- **Análise em Tempo Real:** exibição instantânea da contagem de sólidos, dimensões da caixa envolvente (`mm`), volume total (`cm³`), estimativa de peso em PLA (`1,24 g/cm³`) e alertas visuais para peças flutuando ou fora da área da mesa (com correção em 1 clique).

## ⌨️ Atalhos de Teclado Principais

| Atalho | Ação | Atalho | Ação |
| :--- | :--- | :--- | :--- |
| `Ctrl + G` | Agrupar / Cortar vazios | `K` | Cortar modelo por plano |
| `Ctrl + Shift + G` | Desagrupar | `Shift + O` | Otimizar malha (Coplanar / QEM) |
| `Ctrl + D` | Duplicar inteligente (repetir transformação) | `I` | Ativar Ímã face-a-face |
| `Ctrl + Z` / `Ctrl + Y` | Desfazer / Refazer (até 40 passos) | `L` / `M` | Alinhar / Espelhar |
| `T` / `D` | Empilhar / Apoiar no plano | `O` | Definir origem do modelo |
| `R` / `N` | Régua 3D / Nota 3D | `X` / `V` | Modo Raio-X / Aramado (Wireframe) |
| `Ctrl + H` | Ocultar seleção | `Ctrl + Shift + H` | Mostrar todos os ocultos |

## 🚀 Como Usar

### Opção 1: Online (sem download)
Acesse diretamente pelo navegador: **[ukazxda.github.io/ukazxda/projects/arestacad/index.html](https://www.google.com/search?q=https%3A%2F%2Fukazxda.github.io%2Fukazxda%2Fprojects%2Farestacad%2Findex.html)**

### Opção 2: 100% Offline (Local)
1. Baixe o arquivo `ArestaCAD-v1.5.2.html` na página de [Releases](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FUKAzXDA%2FArestaCAD%2Freleases).
2. Abra o arquivo diretamente com dois cliques em qualquer navegador moderno (Chrome, Edge, Firefox ou Safari).
3. Não é necessário servidor local, Node.js ou conexão com a internet.

## 🛠️ Tecnologias Utilizadas

- **Interface:** HTML5, CSS3, Tailwind CSS (embutido), JavaScript (ES6+) e fonte `Inter`
- **Motor 3D e Geometria:** WebGL, Three.js (`r128` embutido) e motor CSG conforme próprio (`CSG.Solid`) com BVH e decimação QEM
- **Armazenamento e Infraestrutura:** `localStorage` do navegador, GitHub Pages e GitHub Actions

## 🤖 Desenvolvimento e Ferramentas de IA

Este projeto foi idealizado, estruturado e desenvolvido por **[@UKAzXDA](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FUKAzXDA)** com o auxílio de ferramentas gratuitas de Inteligência Artificial:

- **Gemini** (versão gratuita dos modelos)
- **Claude** (versão gratuita dos modelos)

## 📄 Licença e Direitos Autorais

[License: CC BY-NC-ND 4.0](https://www.google.com/search?q=https%3A%2F%2Fcreativecommons.org%2Flicenses%2Fby-nc-nd%2F4.0%2Fdeed.pt-br)

**Copyright © 2026 UKAzXDA — Todos os direitos reservados.**

O **ArestaCAD** é gratuito e distribuído sob a licença **Creative Commons Atribuição-NãoComercial-SemDerivações 4.0 Internacional (CC BY-NC-ND 4.0)**:

- ✅ **Uso Gratuito:** livre para uso pessoal, educacional e offline sem qualquer custo.
- 🚫 **Proibida a Venda:** é estritamente proibida a venda, revenda, aluguel ou cobrança pelo acesso ou download deste software.
- 🚫 **Integridade do Projeto:** não é permitido redistribuir versões modificadas ou derivadas, alterar o nome **ArestaCAD**, remover os créditos ao autor **UKAzXDA** ou retirar o botão de apoio/doação.

Consulte o arquivo [LICENSE](https://www.google.com/search?q=LICENSE) para ler os termos legais completos em Português e Inglês.

&lt;div align=&quot;center&quot;&gt;

Desenvolvido com dedicação por **[@UKAzXDA](https://www.google.com/search?q=https%3A%2F%2Fgithub.com%2FUKAzXDA)** 💚

*Se o ArestaCAD ajudou nos seus projetos, considere apoiar o desenvolvimento via Pix (`ukazxda@gmail.com`) ou pelo botão **Apoiar / Doar** dentro do aplicativo!*

&lt;/div&gt;

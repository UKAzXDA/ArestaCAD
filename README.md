<div align="center">

<a href="https://ukazxda.github.io/ukazxda/projects/arestacad/index.html">
  <img src="https://ukazxda.github.io/ukazxda/projects/arestacad/logo.png" alt="ArestaCAD Logo" width="600">
</a>

### Modelagem 3D paramétrica para projetos mecânicos e impressão 3D

[![Licença](https://img.shields.io/badge/Licen%C3%A7a-CC%20BY--NC--ND%204.0-lightgrey.svg)](LICENSE)
[![Versão](https://img.shields.io/badge/Vers%C3%A3o-v1.5.2-brightgreen.svg)](https://github.com/UKAzXDA/ArestaCAD/releases)
[![Demo](https://img.shields.io/badge/Demo-Online-blue.svg)](https://ukazxda.github.io/ukazxda/projects/arestacad/index.html)
[![Uso](https://img.shields.io/badge/Uso-100%25%20Offline-orange.svg)](https://github.com/UKAzXDA/ArestaCAD/releases)

<br>

[🚀 Abrir ArestaCAD Online](https://ukazxda.github.io/ukazxda/projects/arestacad/index.html) · [📦 Baixar Versão Offline](https://github.com/UKAzXDA/ArestaCAD/blob/main/ArestaCAD-v1.5.2.html) · [📄 Ler Licença](LICENSE)

<br>

</div>

---

## 📌 Sobre o Projeto

O **ArestaCAD** é um aplicativo web de modelagem 3D paramétrica desenvolvido em Português do Brasil para criar peças mecânicas, engrenagens, mecanismos articulados e componentes prontos para **impressão 3D FDM**.

Distribuído em um **único arquivo HTML autossuficiente**, o software é totalmente gratuito, dispensa instalação ou servidores externos, funciona em computadores, tablets e celulares (com suporte a gestos *touch*) e pode ser usado **100% offline**.

---

## ✨ Principais Recursos

- 🧩 **Catálogo de Formas (18 Primitivas e Especiais):** Caixa (com chanfro/raio), Cilindro, Esfera, Cone, Pirâmide, Telhado, Cunha, Telhado Redondo, Polígono (3–12 lados), Toro, Tubo, Estrela (4–12 pontas), Coração, **Texto 3D** e **Rabisco** (desenho livre 2D extrudado), além de formas vazias (*Orifícios*) para corte booleano.
- ⚙️ **Motor Booleano CSG Conforme:** agrupamento e corte de orifícios (`Ctrl+G`), desagrupamento (`Ctrl+Shift+G`) e interseção booleana com aceleração BVH e resolução de *T-junctions*.
- ✂️ **Edição e Precisão Profissional:** Corte por Plano (`K`) em X/Y/Z, Otimizador de Malha (`Shift+O` — coplanar sem perdas ou redução QEM), Ímã face-a-face (`I`), Guias de alinhamento, Alinhar (`L`), Espelhar (`M`), Empilhar (`T`), Apoiar no plano (`D`), Origem Local (`O`), Duplicar Inteligente (`Ctrl+D`) e Matriz Linear/Circular (até 120 cópias).
- 🖥️ **Viewport e Inspeção:** *ViewCube* 3D interativo, câmera Perspectiva/Ortogonal, Raio-X (`X`), Aramado (`V`), Régua 3D (`R`), Notas 3D (`N`), Lista de Objetos (*Outliner*), grade configurável (`0,01` a `5,0 mm`) e mesa de `50×50 mm` a `600×600 mm`.
- 💾 **Projetos Locais e Biblioteca:** painel inicial com salvamento automático opcional (`localStorage`, até 24 projetos com miniatura) e biblioteca reutilizável **Minhas criações**.

---

## ⚙️ Geradores Mecânicos Paramétricos (27 Modelos)

Todos os geradores criam malhas fechadas (*watertight*) apoiadas em `Z = 0`, com **folga de impressão configurável** (`0,2 mm` padrão; `0,3 mm` em roscas) e geometrias otimizadas para impressão FDM sem suportes (flancos a 45° e furos *teardrop*).

| Categoria | Geradores Disponíveis |
| :--- | :--- |
| **Fixação e Roscas** | Parafuso, Parafuso Métrico (M3–M12 Allen/Sextavado), Porca, Porca Borboleta, Manípulo Roscado, Espaçador Hexagonal, Fuso T8, Porca T8, Pote Roscado e Tampa Roscada |
| **Engrenagens e Transmissão** | Engrenagem Reta, Suave, Involuta, Cremalheira, Cremalheira Involuta, Conjunto Planetário, Helicoidal / Espinha de Peixe, Cônica, Sem-fim, Coroa Interna, Roda Dentada, Corrente Articulada (*print-in-place*), Redutor Cicloidal e Catraca com Lingueta |
| **Polias, Eixos, Rolamentos e Perfis** | Polia GT2, Roldana em V, Eixo Escalonado, Eixo Estriado, Came, Rolamento (*print-in-place*), Rolamento Linear, Rolamento Axial (*print-in-place*), Rótula Articulada (*print-in-place*), Botão Serrilhado e Perfil 2020 |
| **Suportes NEMA 17** | Suporte NEMA L, Suporte NEMA Tensor, Suporte NEMA U e Placa NEMA 2020 |
| **Molas e Fluidos** | Mola Helicoidal, Mola Espiral, Mola Cônica, Mola Serpentina Plana, Hélice e Rotor Centrífugo |

---

## 📦 Importação, Exportação e Impressão 3D

- **Importação:** `.STL` (binário e ASCII), `.SVG` (vetores 2D extrudados para 3D) e `.JSON` (projetos editáveis).
- **Exportação:** `.STL` binário (compatível com Cura, PrusaSlicer, OrcaSlicer e Bambu Studio), `.OBJ` e `.JSON` (com opção para exportar apenas a seleção).
- **Análise em Tempo Real:** contagem de sólidos, dimensões da caixa envolvente (`mm`), volume (`cm³`), estimativa de peso em PLA (`1,24 g/cm³`) e alertas para peças flutuando ou fora da mesa.

---

## ⌨️ Atalhos de Teclado

| Atalho | Ação | Atalho | Ação |
| :--- | :--- | :--- | :--- |
| `Ctrl + G` | Agrupar / Cortar vazios | `K` | Cortar modelo por plano |
| `Ctrl + Shift + G` | Desagrupar | `Shift + O` | Otimizar malha (Coplanar / QEM) |
| `Ctrl + D` | Duplicar inteligente | `I` | Ímã face-a-face |
| `Ctrl + Z` / `Ctrl + Y` | Desfazer / Refazer | `L` / `M` | Alinhar / Espelhar |
| `T` / `D` | Empilhar / Apoiar no plano | `O` | Origem do modelo |
| `R` / `N` | Régua 3D / Nota 3D | `X` / `V` | Raio-X / Aramado |
| `Ctrl + H` | Ocultar seleção | `Ctrl + Shift + H` | Mostrar todos os ocultos |

---

## 🚀 Como Usar

- **Online:** acesse diretamente em [ukazxda.github.io/ukazxda/projects/arestacad/index.html](https://ukazxda.github.io/ukazxda/projects/arestacad/index.html).
- **100% Offline:** baixe o arquivo `ArestaCAD-v1.5.2.html` em [Releases](https://github.com/UKAzXDA/ArestaCAD/releases) e abra-o diretamente em qualquer navegador moderno (Chrome, Edge, Firefox ou Safari).

---

## 🛠️ Tecnologias Utilizadas

- **Interface:** HTML5, CSS3, Tailwind CSS (embutido), JavaScript (ES6+) e fonte `Inter`
- **Motor 3D e Geometria:** WebGL, Three.js (`r128` embutido) e motor CSG conforme próprio (`CSG.Solid`) com BVH e decimação QEM
- **Armazenamento e Hospedagem:** `localStorage`, GitHub Pages e GitHub Actions

---

## 🤖 Desenvolvimento e Ferramentas de IA

Este projeto foi idealizado, estruturado e desenvolvido por **[@UKAzXDA](https://github.com/UKAzXDA)** com o auxílio de ferramentas gratuitas de Inteligência Artificial:

- **Gemini** (versão gratuita dos modelos 80%)
- **Claude** (versão gratuita dos modelos 20%)

---

## 📄 Licença e Direitos Autorais

[![License: CC BY-NC-ND 4.0](https://img.shields.io/badge/License-CC%20BY--NC--ND%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.pt-br)

**Copyright © 2026 UKAzXDA — Todos os direitos reservados.**

O **ArestaCAD** é gratuito e distribuído sob a licença **Creative Commons Atribuição-NãoComercial-SemDerivações 4.0 Internacional (CC BY-NC-ND 4.0)**:

- ✅ **Uso Gratuito:** livre para uso pessoal, educacional e offline sem qualquer custo.
- 🚫 **Proibida a Venda:** é estritamente proibida a venda, revenda, aluguel ou cobrança pelo acesso ou download deste software.
- 🚫 **Integridade do Projeto:** não é permitido redistribuir versões modificadas, alterar o nome **ArestaCAD**, remover os créditos ao autor **UKAzXDA** ou retirar o botão de apoio/doação.

Consulte o arquivo [LICENSE](LICENSE) para ler os termos legais completos em Português e Inglês.

---

<div align="center">

Desenvolvido com dedicação por **[@UKAzXDA](https://github.com/UKAzXDA)** 💚

*Se o ArestaCAD ajudou nos seus projetos, considere apoiar o desenvolvimento via Pix (`ukazxda@gmail.com`) ou pelo botão **Apoiar / Doar** dentro do aplicativo!*

</div>

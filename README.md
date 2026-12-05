# 🧠 Busca A\* em Python — Mapa da Romênia

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python">
&#x20; \<img src="[https://img.shields.io/badge/Algoritmo-A\*-orange?style=for-the-badge](https://img.shields.io/badge/Algoritmo-A*-orange?style=for-the-badge)" alt="Algoritmo A\*">
&#x20; \<img src="[https://img.shields.io/badge/Status-Em%20desenvolvimento-yellow?style=for-the-badge](https://img.shields.io/badge/Status-Em%20desenvolvimento-yellow?style=for-the-badge)" alt="Status">
&#x20; \<img src="[https://img.shields.io/badge/Instituição-FATEC-red?style=for-the-badge](https://img.shields.io/badge/Instituição-FATEC-red?style=for-the-badge)" alt="FATEC">
\</p>

\<p align="center">
&#x20; \<strong>Implementação passo a passo do algoritmo de busca A\* (A-Estrela), utilizando Python e o mapa rodoviário da Romênia.\</strong>
\</p>

\<p align="center">
&#x20; \<a href="#-sobre-o-projeto">Sobre\</a> •
&#x20; \<a href="#-objetivos">Objetivos\</a> •
&#x20; \<a href="#-funcionamento-do-algoritmo">Algoritmo\</a> •
&#x20; \<a href="#-estrutura-do-projeto">Estrutura\</a> •
&#x20; \<a href="#-como-executar">Execução\</a> •
&#x20; \<a href="#-desafios-práticos">Desafios\</a>
\</p>

---

## 📖 Sobre o Projeto

Este projeto apresenta a implementação progressiva do algoritmo de busca *A (A-Estrela)*\* utilizando a linguagem Python, desenvolvido como atividade acadêmica da disciplina de Engenharia de Software da Faculdade de Tecnologia (FATEC).

O estudo utiliza o mapa rodoviário da Romênia como representação de um grafo, no qual cada cidade corresponde a um nó e cada estrada representa uma conexão com um custo em quilômetros.

O objetivo principal é encontrar o caminho de menor custo entre uma cidade de origem e uma cidade de destino. O exemplo principal utiliza o percurso entre **Arad e Bucharest**, aplicando uma função heurística para orientar a busca.

O desenvolvimento foi organizado em fases, começando pela exploração dos dados e avançando gradualmente até a implementação completa do algoritmo.

A proposta é compreender não apenas o resultado final, mas também a lógica, as estruturas de dados e as operações utilizadas em cada etapa.

## 🎯 Objetivos

- Compreender o funcionamento do algoritmo de busca A\*.
- Estudar a representação de grafos por meio de dicionários e listas.
- Trabalhar com estruturas de dados como listas, tuplas, conjuntos e dicionários.
- Desenvolver funções para calcular custos de estradas e caminhos.
- Compreender o conceito de heurística e sua aplicação na busca informada.
- Implementar o gerenciamento de fronteiras e nós explorados.
- Desenvolver estruturas condicionais e de repetição aplicadas a algoritmos.
- Aplicar modularização e reutilização de código em Python.
- Utilizar Git e GitHub para versionamento e organização do desenvolvimento.

## 🧮 Funcionamento do Algoritmo A\*

O algoritmo A\* é um método de busca informada utilizado para encontrar caminhos de menor custo em grafos.

Sua escolha de caminho é orientada por uma função de avaliação:

[
f(n) = g(n) + h(n)
]

Onde:

| Elemento | Significado                                                            |
| -------- | ---------------------------------------------------------------------- |
| `g(n)`   | Custo real acumulado desde a cidade de origem até o nó atual.          |
| `h(n)`   | Estimativa do custo restante até o destino, calculada pela heurística. |
| `f(n)`   | Estimativa do custo total do caminho passando pelo nó atual.           |

### Como funciona na prática?

1. O algoritmo recebe uma cidade de origem e uma cidade de destino.
2. Inicializa uma fronteira com o primeiro nó.
3. Calcula os valores de custo e heurística dos caminhos disponíveis.
4. Ordena a fronteira pelo menor valor de `f(n)`.
5. Seleciona o nó mais promissor para expansão.
6. Verifica se o destino foi encontrado.
7. Caso não tenha encontrado, explora os vizinhos e atualiza a fronteira.
8. Repete o processo até encontrar o destino ou esgotar as possibilidades.

### Fluxo simplificado

```mermaid
flowchart TD
    A([Início]) --> B[Definir origem e destino]
    B --> C[Inicializar fronteira]
    C --> D[Ordenar pela menor avaliação f]
    D --> E[Retirar o melhor nó]
    E --> F{É o destino?}
    F -- Sim --> G[Retornar caminho e custo]
    F -- Não --> H[Marcar nó como explorado]
    H --> I[Expandir vizinhos]
    I --> J[Atualizar fronteira]
    J --> K{Existem nós na fronteira?}
    K -- Sim --> D
    K -- Não --> L([Busca encerrada])
    G --> M([Fim])
    L --> M
```

## 🗺️ Resultado da Busca

A execução principal utiliza:

- **Origem:** Arad
- **Destino:** Bucharest

O caminho de menor custo encontrado é:

```text
Arad
  ↓
Sibiu
  ↓
Rimnicu Vilcea
  ↓
Pitesti
  ↓
Bucharest
```

| Informação             |  Resultado |
| ---------------------- | ---------: |
| Distância total        | **418 km** |
| Quantidade de estradas |          4 |
| Cidades percorridas    |          5 |

Esse resultado é utilizado como referência para conferir a implementação do algoritmo.

## 📂 Estrutura do Projeto

A organização dos arquivos separa os dados do mapa, as etapas de desenvolvimento e o programa final.

```text
Astar-Romenia/
│
├── README.md
├── .gitignore
│
├── mapa.py
│
├── fase1_explorar.py
├── fase2_caminhos.py
├── fase3_fronteira.py
├── fase4_expandir.py
├── fase5_busca.py
│
├── a_estrela.py
│
└── desafio1.py
```

### Responsabilidade dos arquivos

| Arquivo              | Responsabilidade                                                  |
| -------------------- | ----------------------------------------------------------------- |
| `mapa.py`            | Armazena o grafo da Romênia e os valores heurísticos.             |
| `fase1_explorar.py`  | Explora os dados, cidades e estradas do mapa.                     |
| `fase2_caminhos.py`  | Implementa funções para calcular custos e valores de avaliação.   |
| `fase3_fronteira.py` | Trabalha com nós, caminhos e organização da fronteira.            |
| `fase4_expandir.py`  | Desenvolve a expansão dos nós e o controle de cidades exploradas. |
| `fase5_busca.py`     | Desenvolve o laço de repetição e a lógica da busca A\*.           |
| `a_estrela.py`       | Reúne a implementação completa do algoritmo.                      |
| `desafio1.py`        | Contém exercícios práticos relacionados à exploração dos dados.   |

**Observação:** os arquivos `desafio2.py` até `desafio6.py` estão previstos para complementar os exercícios e serão adicionados ao repositório após sua implementação.

## 📚 Etapas de Desenvolvimento

O projeto foi dividido em seis fases principais, seguindo uma evolução gradual da lógica de programação até o algoritmo completo.

| Fase | Tema                     | Conteúdo estudado                                             |
| ---- | ------------------------ | ------------------------------------------------------------- |
| 0    | Ambiente e versionamento | Python, Git, GitHub e organização do projeto.                 |
| 1    | Exploração dos dados     | Dicionários, listas, tuplas e laços `for`.                    |
| 2    | Custos e heurísticas     | Funções, `return`, cálculo de caminhos e fórmula `f = g + h`. |
| 3    | Nós e fronteira          | Tuplas, `append()`, `pop()`, `sort()` e `lambda`.             |
| 4    | Expansão de nós          | Conjuntos (`set`), vizinhos, `in` e `continue`.               |
| 5    | Busca A\*                | Laço `while`, controle da fronteira e teste de objetivo.      |
| 6    | Programa completo        | Integração das funções, parâmetros e execução principal.      |

Cada fase foi desenvolvida em um arquivo independente para facilitar a compreensão, os testes e a comparação entre as etapas.

## 🧩 Desafios Práticos

Além das fases principais, o projeto possui exercícios complementares para aprofundar os conceitos estudados.

| Arquivo       | Tema do desafio                                                   |
| ------------- | ----------------------------------------------------------------- |
| `desafio1.py` | Identificação de cidades, heurísticas e estradas do mapa.         |
| `desafio2.py` | Cálculo de um caminho alternativo e análise de `g`, `h` e `f`.    |
| `desafio3.py` | Expansão manual de Sibiu e comparação de critérios de ordenação.  |
| `desafio4.py` | Repetição de seis rodadas e análise da condição de parada.        |
| `desafio5.py` | Comparação entre busca gulosa e A\*.                              |
| `desafio6.py` | Heurística zero, busca de custo uniforme e contagem de iterações. |

Os desafios permitem observar como pequenas mudanças na estratégia de busca podem alterar a quantidade de expansões e o caminho encontrado.

## 🛠️ Tecnologias e Ferramentas

| Tecnologia         | Utilização                                                 |
| ------------------ | ---------------------------------------------------------- |
| Python 3           | Desenvolvimento da lógica e implementação do algoritmo.    |
| Visual Studio Code | Edição e execução dos arquivos Python.                     |
| Git                | Controle de versões e histórico de alterações.             |
| GitHub             | Hospedagem do repositório e organização do projeto.        |
| UML                | Representação visual dos fluxos e da estrutura do sistema. |

## 💻 Como Executar

### 1. Pré-requisitos

Antes de executar o projeto, é necessário possuir:

- Python 3 instalado.
- Git instalado.
- Visual Studio Code (recomendado).

Para verificar a instalação, abra o terminal:

```bash
python --version
git --version
```

No Windows, caso o comando `python` não funcione, experimente:

```bash
py --version
```

### 2. Clonar o repositório

```bash
git clone https://github.com/1Soryuu/Astar-Romenia.git
```

### 3. Acessar a pasta do projeto

```bash
cd Astar-Romenia
```

### 4. Abrir no Visual Studio Code

```bash
code .
```

### 5. Executar o algoritmo completo

```bash
python a_estrela.py
```

No Windows, também é possível utilizar:

```bash
py a_estrela.py
```

### 6. Executar as fases individualmente

Para acompanhar o desenvolvimento passo a passo:

```bash
python fase1_explorar.py
python fase2_caminhos.py
python fase3_fronteira.py
python fase4_expandir.py
python fase5_busca.py
```

Cada arquivo representa uma etapa independente do estudo. Os resultados dependem do conteúdo implementado em cada fase.

## 🌱 Versionamento com Git

O Git foi utilizado para registrar a evolução do projeto e manter o histórico das implementações.

Os principais comandos utilizados foram:

```bash
# Verificar alterações
git status

# Adicionar arquivos
git add .

# Registrar alterações
git commit -m "Descrição da alteração"

# Enviar alterações ao GitHub
git push

# Consultar histórico
git log --oneline

# Consultar branches
git branch
```

O desenvolvimento foi organizado em commits progressivos, permitindo acompanhar as alterações realizadas durante cada etapa.

## 📖 Referência Bibliográfica

RUSSELL, Stuart; NORVIG, Peter. **Inteligência Artificial**. 3. ed. Rio de Janeiro: Elsevier, 2013. Capítulo 3.

Material de apoio: *Busca A* em Python — passo a passo, de Arad a Bucareste. Roteiro acadêmico da disciplina de Engenharia de Software.

## 👨‍💻 Autor

**Victor Yamada Miyashiro**

Estudante de Análise e Desenvolvimento de Sistemas — FATEC.

GitHub: [@1Soryuu](https://github.com/1Soryuu)

---

\<p align="center">   Desenvolvido para fins acadêmicos e de aprendizagem em Engenharia de Software. \</p>

\<p align="center">   \<strong>Estudando algoritmos, estruturas de dados e inteligência artificial com Python.\</strong> \</p>

# 🇷🇴 Busca A* — Problema da Romênia

<p align="center">
  <strong>Implementação do algoritmo A* (A-Estrela) utilizando Python</strong>
  <br>
  Projeto acadêmico de Engenharia de Software — FATEC
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.14-blue?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Algoritmo-A*-green" alt="A estrela">
  <img src="https://img.shields.io/badge/Status-Em%20desenvolvimento-yellow" alt="Status">
  <img src="https://img.shields.io/badge/Projeto-Acadêmico-purple" alt="Projeto acadêmico">
</p>

---

## 📌 Sobre o projeto

Este projeto tem como objetivo implementar e compreender o funcionamento do **algoritmo A* (A-Estrela)**, utilizando o mapa de cidades da Romênia como cenário de estudo.

A proposta consiste em encontrar o caminho de menor custo entre duas cidades, considerando as distâncias reais entre elas e uma estimativa da distância restante até o destino.

O desenvolvimento é realizado de maneira progressiva, dividido em seis fases de implementação, partindo da compreensão das estruturas de dados em Python até a construção do algoritmo completo.

O problema utilizado como referência é a busca do melhor caminho entre **Arad e Bucareste (Bucharest)**.

## 🎯 Objetivos

- Compreender a lógica de funcionamento do algoritmo A*.
- Aplicar conceitos de programação utilizando Python.
- Trabalhar com estruturas de dados, como listas, dicionários, tuplas e conjuntos.
- Implementar funções para calcular custos e percorrer caminhos.
- Compreender o funcionamento de heurísticas.
- Aplicar o conceito de fronteira e nós explorados.
- Desenvolver um algoritmo de busca capaz de encontrar o caminho de menor custo.
- Utilizar Git e GitHub para documentar a evolução do desenvolvimento.

## 🧠 Como funciona o algoritmo A*?

O algoritmo A* é um algoritmo de busca informada que utiliza duas informações principais para decidir qual caminho explorar:

- **g(n):** custo real acumulado desde a cidade inicial até a cidade atual.
- **h(n):** estimativa do custo restante até o destino, utilizando a distância em linha reta.
- **f(n):** estimativa do custo total do caminho, calculada pela soma de g(n) e h(n).

### Fórmula principal

\[
f(n) = g(n) + h(n)
\]

O algoritmo prioriza os nós que apresentam o menor valor de f(n), buscando encontrar uma solução de menor custo.

### Exemplo

| Cidade | g(n) | h(n) | f(n) |
|---|---:|---:|---:|
| Arad | 0 | 366 | 366 |
| Sibiu | 140 | 253 | 393 |
| Rimnicu Vilcea | 220 | 193 | 413 |
| Pitesti | 317 | 100 | 417 |
| Bucharest | 418 | 0 | 418 |

## 🗺️ Problema da Romênia

O mapa representa cidades conectadas por estradas, nas quais cada conexão possui um custo em quilômetros.

O algoritmo utiliza essas conexões para explorar diferentes possibilidades e encontrar o caminho de menor custo entre a origem e o destino.

**Origem:** Arad

**Destino:** Bucharest

**Resultado esperado:**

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

**Custo total: 418 km**

## 📚 Desenvolvimento por fases

O projeto foi dividido em seis fases para facilitar o aprendizado e a implementação progressiva do algoritmo.

### Fase 0 — Ambiente, Git e GitHub

Preparação do ambiente de desenvolvimento, instalação das ferramentas necessárias e criação do repositório.

**Conteúdos:**
- Instalação do Python.
- Configuração do Git.
- Utilização do Visual Studio Code.
- Criação e clonagem do repositório.
- Primeiros comandos de commit e push.

### Fase 1 — Navegação nos dados

Arquivo principal: `fase1_explorar.py`

Arquivo de dados: `mapa.py`

Nesta fase, são exploradas as informações do mapa da Romênia e suas estruturas de dados.

**Conteúdos:**
- Dicionários (`dict`).
- Listas (`list`).
- Tuplas (`tuple`).
- Laços de repetição (`for`).
- Acesso aos elementos de estruturas de dados.
- Consulta dos vizinhos de cada cidade.
- Compreensão dos valores heurísticos.

### Fase 2 — Funções, custo de caminho e heurística

Arquivo principal: `fase2_caminhos.py`

Nesta etapa, são criadas funções responsáveis por consultar o custo de uma estrada e calcular o custo total de um caminho.

**Conteúdos:**
- Definição de funções (`def`).
- Parâmetros e retorno (`return`).
- Condicionais (`if`).
- Comparações (`==`).
- Laços com `range()`.
- Acumuladores.
- Fatias de listas (slicing).
- Formatação de resultados.

Também são apresentados os conceitos de g(n), h(n) e f(n).

### Fase 3 — O nó de busca e a fronteira

Arquivo principal: `fase3_fronteira.py`

Nesta fase, é construída manualmente a estrutura responsável por armazenar os caminhos que ainda precisam ser explorados.

Cada nó possui quatro informações:

```python
(f, g, cidade, caminho)
```

**Conteúdos:**
- Tuplas com múltiplas informações.
- Listas de nós.
- Inserção de elementos com `append()`.
- Remoção com `pop(0)`.
- Ordenação com `sort()`.
- Funções lambda.
- Construção de novos caminhos.

### Fase 4 — Expansão de nós e explorados

Arquivo principal: `fase4_expandir.py`

Nesta etapa, a expansão dos nós passa a ser organizada em funções, permitindo percorrer os vizinhos de uma cidade e atualizar a fronteira.

Também é introduzido o conjunto de cidades exploradas, evitando expansões desnecessárias.

**Conteúdos:**
- Conjuntos (`set`).
- Operador `in`.
- Controle de elementos já explorados.
- `continue`.
- Funções de expansão.
- Organização e atualização da fronteira.

### Fase 5 — Laço principal da busca A*

Arquivo principal: `fase5_busca.py`

Nesta fase, as etapas anteriores são integradas em um processo de busca automatizado.

O algoritmo passa a repetir as operações até encontrar o destino ou esgotar as possibilidades.

**Conteúdos:**
- Laço `while`.
- Condições de encerramento.
- Seleção do nó de menor custo.
- Expansão de vizinhos.
- Teste de objetivo.
- Atualização da fronteira.
- Controle dos nós explorados.

### Fase 6 — Programa completo

Arquivo principal: `a_estrela.py`

Etapa final do desenvolvimento, na qual o algoritmo é organizado em uma implementação completa e reutilizável.

O programa recebe o grafo, a heurística, a cidade inicial e o destino como parâmetros.

**Conteúdos:**
- Organização do programa em funções.
- Parâmetros com valores padrão.
- Utilização de `dict.get()`.
- Contagem de iterações.
- Impressão do histórico de expansão.
- Função principal `main()`.
- Estrutura `if __name__ == '__main__'`.
- Testes de validação do resultado.

## 🧩 Desafios propostos

Além das fases de implementação, o roteiro apresenta exercícios complementares para aprofundar a compreensão do algoritmo.

Os desafios devem ser organizados em arquivos separados e enviados ao GitHub.

| Arquivo | Desafios |
|---|---|
| `desafio1.py` | Cidades com uma estrada, heurística menor que 200 km e estrada mais longa. |
| `desafio2.py` | Custo de um caminho alternativo e análise dos valores g, h e f. |
| `desafio3.py` | Expansão manual de Sibiu e comparação com busca de custo uniforme. |
| `desafio4.py` | Execução de seis rodadas e identificação da condição de parada. |
| `desafio5.py` | Comparação entre A* e busca gulosa. |
| `desafio6.py` | Heurística zero, novas cidades de origem e contagem de iterações. |

## 🛠️ Tecnologias utilizadas

- **Python:** linguagem utilizada para desenvolver o algoritmo.
- **Visual Studio Code:** ambiente de desenvolvimento.
- **Git:** controle de versão do projeto.
- **GitHub:** armazenamento e documentação do código.

## ▶️ Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/1Soryuu/Astar-Romenia.git
```

### 2. Entrar na pasta

```bash
cd Astar-Romenia
```

### 3. Executar o programa completo

```bash
python a_estrela.py
```

### 4. Executar uma fase específica

```bash
python fase1_explorar.py
python fase2_caminhos.py
python fase3_fronteira.py
python fase4_expandir.py
python fase5_busca.py
```

### 5. Executar os desafios

```bash
python desafio1.py
```

Os demais desafios podem ser executados da mesma maneira, substituindo o número do arquivo.

## 📊 Resultado esperado

Ao executar o programa completo, o algoritmo deverá encontrar o seguinte caminho:

```text
Arad -> Sibiu -> Rimnicu Vilcea -> Pitesti -> Bucharest
```

| Informação | Resultado |
|---|---:|
| Cidade inicial | Arad |
| Cidade de destino | Bucharest |
| Custo total | 418 km |
| Quantidade de estradas | 4 |
| Iterações da busca | 6 |

O resultado demonstra que o caminho com menor custo não necessariamente é aquele com menos cidades ou menos conexões.

## 🌿 Organização e versionamento Git

O desenvolvimento é registrado por meio de commits, permitindo acompanhar a evolução do projeto em cada fase.

Cada etapa deve ser salva no GitHub por meio dos comandos:

```bash
git status
git add .
git commit -m "Descrição da alteração"
git push
```

Ao finalizar todas as fases, será criada a tag `v1.0`, identificando a versão final do projeto.

## 📖 Referência bibliográfica

RUSSELL, Stuart; NORVIG, Peter. **Inteligência Artificial**. 3. ed. Rio de Janeiro: Elsevier, 2013.

Capítulo 3 — Busca informada e exploração.

---

<p align="center">
  Desenvolvido por <strong>Victor Yamada Miyashiro</strong>
  <br>
  Análise e Desenvolvimento de Sistemas — FATEC
  <br>
  Projeto acadêmico de Engenharia de Software
</p>

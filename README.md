# Projeto Catapulta Virtual - Grupo 4

Este repositório contém o desenvolvimento do projeto prático de modelagem estatística e otimização numérica aplicado à catapulta virtual da **SigmaZone**, desenvolvido para a disciplina de **Programação para IA: Python** no curso de Especialização em Inteligência Artificial da **PUC-SP**.

O objetivo do projeto foi criar um modelo polinomial de 2ª ordem capaz de prever a distância dos lançamentos e, em seguida, otimizar as configurações dos cinco fatores físicos para atingir o **alvo exato de 250 cm**.

---

## Estrutura do Repositório

O projeto foi estruturado seguindo as boas práticas de Engenharia de Software e Programação Orientada a Objetos (POO):

```text
projeto-catapulta/
├── catapulta/              # Módulo principal da aplicação (POO)
│   ├── __init__.py         # Inicializador do pacote
│   ├── data_loader.py      # Carregamento e tratamento dos dados
│   ├── model.py            # Classe principal que gerencia o pipeline
│   ├── fitting.py          # Ajuste do modelo por Mínimos Quadrados
│   ├── optimization.py     # Algoritmos de otimização (Local e Global)
│   └── visualization.py    # Geração dos gráficos do relatório
├── data/                   # Base de dados do experimento
│   └── catapulta_doe.csv
├── notebooks/              # Notebook para demonstração
│   └── demo.ipynb
├── docs/                   # Documentação e relatório técnico
│   └── Projeto Catapulta - Grupo 4.pdf
├── requirements.txt        # Dependências do projeto
└── README.md               # Este arquivo
```

---

##  Objetivos do Projeto

* Construir um modelo matemático capaz de prever a distância de lançamento da catapulta virtual.
* Aplicar técnicas de regressão polinomial de segunda ordem.
* Avaliar a qualidade do ajuste utilizando métricas estatísticas.
* Encontrar automaticamente a melhor configuração dos parâmetros para atingir uma distância-alvo de **250 cm**.
* Comparar métodos de otimização local e global.

---

## Variáveis do Problema

A catapulta virtual possui cinco variáveis de controle:

| Variável             | Descrição            |
| -------------------- | -------------------- |
| Release Angle (A)    | Ângulo de soltura    |
| Firing Angle (B)     | Ângulo de disparo    |
| Cup Elevation (C)    | Elevação do copo     |
| Pin Elevation (D)    | Elevação do pino     |
| Bungee Elevation (E) | Elevação do elástico |

### Variável Resposta

* **Distance (Y):** distância final atingida pelo projétil (cm).

---

##  Metodologia

O desenvolvimento foi dividido nas seguintes etapas:

### 1. Carregamento e Tratamento dos Dados

* Importação da base experimental.
* Validação dos dados.
* Preparação para modelagem.

### 2. Construção do Modelo

Foi utilizado um modelo polinomial de segunda ordem contendo:

* Termos lineares;
* Termos quadráticos;
* Interações entre variáveis.

Os coeficientes foram estimados utilizando o método dos **Mínimos Quadrados Ordinários (OLS)** com a biblioteca NumPy.

### 3. Avaliação do Modelo

O desempenho foi avaliado por meio de:

* Coeficiente de Determinação (R²);
* Validação Cruzada (5-Fold Cross Validation);
* Raiz do Erro Quadrático Médio (RMSE);
* Análise gráfica dos resíduos.

### 4. Otimização

Foram aplicadas duas abordagens:

#### Otimização Local

* Algoritmo L-BFGS-B.

#### Otimização Global

* Differential Evolution.

Ambos os métodos foram implementados utilizando a biblioteca `scipy.optimize`.

---

##  Resultados do Modelo

O modelo apresentou excelente desempenho preditivo, demonstrando elevada capacidade de generalização.

### Métricas de Treinamento

| Métrica | Resultado |
| ------- | --------- |
| R²      | 0,9934    |
| RMSE    | 6,57 cm   |

O modelo explica aproximadamente **99,34% da variabilidade observada** na distância dos lançamentos.

### Validação Cruzada (5-Fold)

| Métrica    | Resultado Médio |
| ---------- | --------------- |
| R² Médio   | 0,9912          |
| RMSE Médio | 6,84 cm         |

A proximidade entre as métricas de treinamento e validação demonstra que o modelo possui excelente capacidade de generalização e não apresenta evidências de overfitting.

---

##  Configuração Ótima Encontrada

Objetivo: atingir exatamente **250 cm** de distância.

| Variável             | Unidade | Configuração Ideal |
| -------------------- | ------- | ------------------ |
| Release Angle (A)    | graus   | 176,00             |
| Firing Angle (B)     | graus   | 107,84             |
| Cup Elevation (C)    | mm      | 273,01             |
| Pin Elevation (D)    | mm      | 155,48             |
| Bungee Elevation (E) | mm      | 167,75             |

### Resultado Final

| Métrica            | Valor     |
| ------------------ | --------- |
| Distância Prevista | 250,00 cm |
| Erro Absoluto      | 0,00 cm   |

Os algoritmos de otimização local e global convergiram para soluções equivalentes, atingindo o alvo proposto com erro praticamente nulo.

---

##  Como Executar o Projeto

### Clonar o Repositório

```bash
git clone https://github.com/DouglasEsteves98/Projeto_catapulta.git
cd Projeto_catapulta
```

### Instalar Dependências

```bash
pip install -r requirements.txt
```

### Executar a Demonstração

Abra o arquivo:

```text
notebooks/demo.ipynb
```

em um ambiente Jupyter Notebook ou VS Code e execute todas as células para visualizar:

* Ajuste do modelo;
* Métricas de desempenho;
* Processo de otimização;
* Gráficos gerados automaticamente.

---

##  Tecnologias Utilizadas

* Python 3
* NumPy
* Pandas
* SciPy
* Matplotlib
* Scikit-Learn
* Jupyter Notebook

---

##  Integrantes do Grupo 4

* Douglas Esteves
* Thiago Americo
* Ricardo Calvoso
* Vitor Gregory

---

##  Referências

* Material da disciplina Programação para IA: Python – PUC-SP.
* Documentação oficial do Python.
* Documentação das bibliotecas NumPy, Pandas, SciPy e Scikit-Learn.
* Plataforma SigmaZone – Catapulta Virtual.

---

##  Observação

Este projeto foi desenvolvido exclusivamente para fins acadêmicos como atividade avaliativa da Especialização em Inteligência Artificial da PUC-SP.

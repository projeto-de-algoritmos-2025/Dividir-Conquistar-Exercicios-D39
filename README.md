# Simulador de Bagagem - Algoritmo Knapsack

**Conteúdo da Disciplina**: Programação Dinâmica (PD)<br>
**Dupla**: 39   

## Alunos
| Matrícula    | Aluno |
| -- | -- |
| 19/0083590    | Amanda Alves Campos |
| 21/1062900    | Caio Lucas Lelis Borges |

## Sobre 

Este projeto utiliza **Programação Dinâmica** através do algoritmo **Knapsack (Mochila)**. O projeto simula uma situação real: **montar a bagagem ideal para uma viagem**, respeitando os limites de peso das companhias aéreas.

## Screenshots

<p align="center"><b>Imagem 1: Seleção de Itens</b></p>

![Seleção de Itens](assets/selecao_itens.png)

<p align="center"><b>Imagem 2: Resultados do Algoritmo</b></p>

![Resultados do Algoritmo](assets/resultados_algoritmo.png)

<p align="center"><b>Imagem 3: Análise do Algoritmo</b></p>

![Análise do Algoritmo](assets/analise_algoritmo.png)

<p align="center"><b>Imagem 4: Guia de Uso</b></p>

![Guia de Uso](assets/guia_uso.png)

## Instalação e Uso

**Linguagem**: Python 3.8+<br>
**Framework**: Streamlit (aplicação web)<br>

### 1. Pré-requisitos
```bash
# Verificar versão do Python
python --version  # Deve ser 3.8 ou superior
```

### 2. Clonar o Repositório
```bash
git clone https://github.com/projeto-de-algoritmos-2025/PD-Bagagem.git
cd PD-Bagagem
```

### 3. Instalar Dependências
```bash
# Instalar bibliotecas necessárias
pip install -r requirements.txt

# Ou instalar manualmente:
pip install streamlit pandas plotly numpy
```

### 4. Executar a Aplicação
```bash
# Iniciar a aplicação Streamlit
streamlit run app.py

```

### 5. Acessar a Aplicação
- Abra o navegador em: **http://localhost:8501**
- A interface web será carregada automaticamente


## Como Usar

### Passo a Passo

1. **Configurar Bagagem**: Escolha entre Bagagem de Mão (10kg) ou Despacho (23kg)
2. **Filtrar Itens**: Use os filtros de categoria e ordenação para explorar os 70+ itens
3. **Adicionar Itens Personalizados**: Se necessário, crie novos itens com peso, utilidade e categoria
4. **Selecionar Itens**: Marque os itens que deseja levar na viagem
5. **Executar Algoritmo**: Clique no botão para executar o algoritmo Knapsack
6. **Analisar Resultados**: Veja a solução ótima e compare com sua seleção inicial

### Dicas de Uso

- **Comparação**: Use o botão "Comparar com Outro Tipo de Bagagem" para ver diferenças
- **Guia Educacional**: Consulte a aba "Guia de Uso" para explicações detalhadas

## Estrutura do Projeto

```
PD-Bagagem/
├── app.py                      # Aplicação web principal
├── knapsack_solver.py          # Algoritmo de programação dinâmica  
├── itens_database.py           # Base de dados com 70+ itens
├── requirements.txt            # Dependências do projeto
├── README.md                   # Documentação
├── .streamlit/                 # Configurações do Streamlit
│   └── config.toml            
```

### Arquivos Principais

- **`app.py`**: Interface web minimalista com Streamlit
- **`knapsack_solver.py`**: Implementação do algoritmo Knapsack com DP
- **`itens_database.py`**: Base de dados com itens realistas de viagem

## Outros

### Vídeo de Apresentação

[Link do vídeo](https://www.youtube.com/watch?v=Ru6m-T-ohr4)

"""
Aplicação web simples para executar e visualizar o algoritmo Knapsack com Programação Dinâmica.
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import time
from knapsack_solver import KnapsackSolver, Item
from itens_database import obter_itens_viagem, obter_categorias_disponiveis

# Configuração da página
st.set_page_config(
    page_title="Simulador de Bagagem",
    page_icon="✈️", 
    layout="wide", 
    initial_sidebar_state="expanded"
)

# CSS 
st.markdown("""
<style>
    /* Header Minimalista */
    .main-header {
        text-align: center;
        padding: 1.5rem 0;
        margin-bottom: 2rem;
    }
    .main-title {
        color: #2c3e50;
        font-size: 2.2rem;
        font-weight: 600;
        margin: 0;
        letter-spacing: -0.5px;
    }
    .main-subtitle {
        color: #7f8c8d;
        font-size: 1.1rem;
        font-weight: 400;
        margin: 0.3rem 0 0 0;
    }
    
    /* Caixas de Status Minimalistas */
    .warning-box {
        background: #fefefe;
        border: 1px solid #e67e22;
        border-radius: 4px;
        padding: 1rem;
        margin: 1rem 0;
        border-left: 3px solid #e67e22;
    }
    .success-box {
        background: #fefefe;
        border: 1px solid #27ae60;
        border-radius: 4px;
        padding: 1rem;
        margin: 1rem 0;
        border-left: 3px solid #27ae60;
    }
    .info-box {
        background: #fefefe;
        border: 1px solid #3498db;
        border-radius: 4px;
        padding: 1rem;
        margin: 1rem 0;
        border-left: 3px solid #3498db;
    }
    
    /* Melhorias gerais */
    .stDataFrame {
        font-size: 14px;
    }
    .step-box {
        background: #fefefe;
        border: 1px solid #ecf0f1;
        border-radius: 4px;
        padding: 1rem;
        margin: 0.5rem 0;
        border-left: 3px solid #95a5a6;
    }
    .step-number {
        background: #2c3e50;
        color: white;
        border-radius: 50%;
        width: 28px;
        height: 28px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: 500;
        margin-right: 12px;
        font-size: 14px;
    }
    
    /* Estilização das Abas - Minimalista */
    .stTabs [data-baseweb="tab-list"] {
        gap: 0px;
        margin-bottom: 2rem;
        border-bottom: 1px solid #e9ecef;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: auto;
        padding: 12px 20px;
        background-color: transparent;
        border: none;
        border-bottom: 2px solid transparent;
        color: #6c757d;
        font-size: 18px;
        font-weight: 500;
        border-radius: 0;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: transparent !important;
        color: #2c3e50 !important;
        border-bottom-color: #2c3e50 !important;
        font-weight: 600;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: transparent;
        color: #495057;
    }
    
    .stTabs [aria-selected="true"]:hover {
        color: #2c3e50 !important;
    }
</style>
""", unsafe_allow_html=True)

if 'solver' not in st.session_state:
    st.session_state.solver = None
if 'resultado' not in st.session_state:
    st.session_state.resultado = None
if 'algoritmo_executado' not in st.session_state:
    st.session_state.algoritmo_executado = False
if 'mostrar_resultados' not in st.session_state:
    st.session_state.mostrar_resultados = False
if 'unique_counter' not in st.session_state:
    st.session_state.unique_counter = 0
if 'itens_selecionados' not in st.session_state:
    st.session_state.itens_selecionados = set() 

def incrementar_contador():
    """Incrementa contador para IDs únicos"""
    st.session_state.unique_counter += 1
    return st.session_state.unique_counter

def criar_configuracao():
    """Cria configurações na sidebar"""
    
    st.sidebar.header("Configurações")
    
    # Tipo de bagagem
    st.sidebar.subheader("Tipo de Bagagem")
    tipo_bagagem = st.sidebar.radio(
        "Selecione:",
        ["Bagagem de Mão (10kg)", "Bagagem de Despacho (23kg)"],
        key="tipo_bagagem"
    )
    
    capacidade = 10 if "Mão" in tipo_bagagem else 23
    st.sidebar.write(f"**Capacidade: {capacidade} kg**")
    
    return capacidade

def criar_header():
    """Cria o header minimalista da aplicação"""
    st.markdown("""
    <div class="main-header">
        <h1 class="main-title">Simulador de Bagagem</h1>
        <p class="main-subtitle">Algoritmo Knapsack com Programação Dinâmica</p>
    </div>
    """, unsafe_allow_html=True)
    
def criar_aba_ajuda():
    """Cria a aba de ajuda com passo a passo"""
    st.header("Como Usar o Simulador")
    
    st.markdown("""
    <div class="info-box">
        <strong>Objetivo:</strong> Aprender como o algoritmo Knapsack com Programação Dinâmica 
        encontra a combinação ótima de itens que maximiza a utilidade respeitando o limite de peso.
    </div>
    """, unsafe_allow_html=True)
    
    st.subheader("Passo a Passo")
    
    # Passo 1
    st.markdown("""
    <div class="step-box">
        <div style="display: flex; align-items: center;">
            <div class="step-number">1</div>
            <div>
                <strong>Configure sua bagagem</strong><br>
                <small>Na barra lateral, escolha entre Bagagem de Mão (10kg) ou Bagagem de Despacho (23kg)</small>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Passo 2
    st.markdown("""
    <div class="step-box">
        <div style="display: flex; align-items: center;">
            <div class="step-number">2</div>
            <div>
                <strong>Filtre e ordene os itens</strong><br>
                <small>Use os filtros de categoria e ordenação para explorar os 70+ itens disponíveis</small>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Passo 3
    st.markdown("""
    <div class="step-box">
        <div style="display: flex; align-items: center;">
            <div class="step-number">3</div>
            <div>
                <strong>Selecione os itens desejados</strong><br>
                <small>Clique nos checkboxes dos itens que você gostaria de levar na viagem</small>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Passo 4
    st.markdown("""
    <div class="step-box">
        <div style="display: flex; align-items: center;">
            <div class="step-number">4</div>
            <div>
                <strong>Execute o algoritmo</strong><br>
                <small>Escolha o modo de visualização e clique em "Executar Algoritmo Knapsack"</small>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Passo 5
    st.markdown("""
    <div class="step-box">
        <div style="display: flex; align-items: center;">
            <div class="step-number">5</div>
            <div>
                <strong>Analise os resultados</strong><br>
                <small>Veja a solução ótima, compare com sua seleção inicial e entenda as decisões do algoritmo</small>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Observações importantes
    st.subheader("Observações Importantes")
    st.markdown("""
        **Entendendo a Razão U/P:**
        - Utilidade ÷ Peso = Eficiência do item
        - Razão alta = mais utilidade por kg
        - A Programação Dinâmica considera todas as combinações, não apenas a razão U/P
        """)
        
    st.markdown("""
        **Análise Final:**
        - Compara sua seleção vs solução ótima
        - Explica por que alguns itens não foram incluídos
        - Mostra estatísticas detalhadas
        """)
    

def criar_adicionar_item():
    """Cria seção para adicionar novo item personalizado"""
    with st.expander("Adicionar Novo Item"):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            nome_item = st.text_input("Nome do Item:", key="novo_item_nome")
        
        with col2:
            peso_item = st.number_input(
                "Peso (kg):", 
                min_value=0.1, 
                max_value=50.0, 
                value=1.0, 
                step=0.1,
                key="novo_item_peso"
            )
        
        with col3:
            utilidade_item = st.number_input(
                "Utilidade:", 
                min_value=1, 
                max_value=100, 
                value=10, 
                step=1,
                key="novo_item_utilidade"
            )
        
        col4, col5 = st.columns(2)
        
        with col4:
            categoria_item = st.selectbox(
                "Categoria:",
                obter_categorias_disponiveis(),
                key="novo_item_categoria"
            )
        
        with col5:
            if st.button("Adicionar Item", type="primary"):
                if nome_item and nome_item.strip():
                    # Cria novo item
                    novo_item = Item(nome_item.strip(), peso_item, utilidade_item, categoria_item)
                    
                    # Adiciona à sessão (lista de itens personalizados)
                    if 'itens_personalizados' not in st.session_state:
                        st.session_state.itens_personalizados = []
                    
                    st.session_state.itens_personalizados.append(novo_item)
                    st.success(f"Item '{nome_item}' adicionado com sucesso!")
                    st.rerun()
                else:
                    st.error("Por favor, insira um nome para o item.")

def criar_selecao_itens(capacidade):
    """Cria a seção principal de seleção de itens"""
    
    # Explicação da razão utilidade/peso
    with st.expander("Por que a Razão Utilidade/Peso é importante?"):
        st.write("""
        **A Razão Utilidade/Peso** indica quantos pontos de utilidade você ganha por cada kg de peso.
        
        - **Razão alta**: Item muito eficiente (ex: documentos = 10 utilidade / 0.1 kg = 100)
        - **Razão baixa**: Item menos eficiente (ex: notebook = 9 utilidade / 2.2 kg = 4.1)
        
        Embora algoritmos gananciosos ordenem apenas por essa razão, o **Knapsack com Programação Dinâmica**
        encontra a combinação ótima considerando também como os itens se complementam.
        """)
    
    # Filtros simples
    st.subheader("Filtros de Itens")
    col1, col2 = st.columns(2)
    
    with col1:
        categoria = st.selectbox(
            "Categoria:",
            ["Todas"] + obter_categorias_disponiveis(),
            key="categoria_filtro"
        )
    
    with col2:
        ordenar_por = st.selectbox(
            "Ordenar por:",
            ["Razão Utilidade/Peso", "Nome", "Peso", "Utilidade"],
            key="ordenar_filtro"
        )
    
    # Seção para adicionar novos itens
    criar_adicionar_item()
    
    # Carrega e filtra itens
    todos_itens = obter_itens_viagem()
    
    # Adiciona itens personalizados se existirem
    if 'itens_personalizados' in st.session_state:
        todos_itens.extend(st.session_state.itens_personalizados)
    
    if categoria != "Todas":
        itens_filtrados = [item for item in todos_itens if item.categoria == categoria]
    else:
        itens_filtrados = todos_itens
    
    # Ordena itens
    if ordenar_por == "Razão Utilidade/Peso":
        itens_filtrados.sort(key=lambda x: x.razao_utilidade_peso(), reverse=True)
    elif ordenar_por == "Nome":
        itens_filtrados.sort(key=lambda x: x.nome)
    elif ordenar_por == "Peso":
        itens_filtrados.sort(key=lambda x: x.peso)
    elif ordenar_por == "Utilidade":
        itens_filtrados.sort(key=lambda x: x.utilidade, reverse=True)
    
    # Cria DataFrame para seleção
    df_itens = pd.DataFrame([
        {
            'Selecionar': False,
            'Nome': item.nome,
            'Peso (kg)': f"{item.peso:.1f}",
            'Utilidade': item.utilidade,
            'Razão U/P': f"{item.razao_utilidade_peso():.1f}",
            'Categoria': item.categoria,
            '_objeto': item
        }
        for item in itens_filtrados
    ])
    
    st.subheader("Seleção de Itens")
    st.write(f"**{len(itens_filtrados)} itens** disponíveis")
    
    # Interface de seleção
    col1, col2 = st.columns([3, 1])
    
    with col1:
        # Lista de itens com checkboxes
        itens_selecionados = []
        
        st.write("**Clique para selecionar os itens desejados:**")
        
        for idx, row in df_itens.iterrows():
            item_obj = row['_objeto']
            
            # Verifica se o item está na seleção persistente
            valor_inicial = item_obj.nome in st.session_state.itens_selecionados
            
            selected = st.checkbox(
                f"**{row['Nome']}** | {row['Peso (kg)']}kg | Utilidade: {row['Utilidade']} | Razão: {row['Razão U/P']}",
                value=valor_inicial,
                key=f"item_checkbox_{idx}_{item_obj.nome.replace(' ', '_')}"
            )
            
            # Atualiza o session_state com base na seleção
            if selected:
                st.session_state.itens_selecionados.add(item_obj.nome)
                itens_selecionados.append(item_obj)
            else:
                st.session_state.itens_selecionados.discard(item_obj.nome)
        
        # Reconstrói a lista de itens selecionados a partir de todos os itens disponíveis
        todos_itens = obter_itens_viagem()
        itens_selecionados_completos = [
            item for item in todos_itens 
            if item.nome in st.session_state.itens_selecionados
        ]
    
    with col2:
        # Resumo da seleção
        st.subheader("Resumo da Seleção")
        
        if itens_selecionados_completos:
            peso_total = sum(item.peso for item in itens_selecionados_completos)
            util_total = sum(item.utilidade for item in itens_selecionados_completos)
            
            st.metric("Itens", len(itens_selecionados_completos))
            st.metric("Peso Total", f"{peso_total:.1f}kg")
            st.metric("Utilidade", util_total)
            st.metric("Capacidade", f"{capacidade}kg")
            
            # Verificação de capacidade
            if peso_total > capacidade:
                st.markdown("""
                <div class="warning-box">
                <strong>Peso excede capacidade!</strong><br>
                O algoritmo otimizará automaticamente.
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="success-box">
                <strong>Peso dentro da capacidade</strong>
                </div>
                """, unsafe_allow_html=True)
            
            # Mostra itens selecionados (incluindo os que podem estar filtrados)
            if len(itens_selecionados_completos) != len(itens_selecionados):
                itens_nao_visiveis = len(itens_selecionados_completos) - len(itens_selecionados)
                st.info(f"{itens_nao_visiveis} item(s) selecionado(s) não estão visíveis no filtro atual")
            
            # Botão para limpar seleção
            if st.button("Limpar Seleção", key="limpar_selecao"):
                st.session_state.itens_selecionados.clear()
                st.rerun()
        else:
            st.write("Nenhum item selecionado")
            
        # Botão para limpar seleção
        if st.session_state.itens_selecionados:
            if st.button("Limpar Toda Seleção", key="limpar_selecao_sempre"):
                st.session_state.itens_selecionados.clear()
                st.rerun()
    
    return itens_selecionados_completos

def executar_algoritmo(solver):
    """Executa o algoritmo com loading simples"""
    
    st.subheader("Execução do Algoritmo")
    
    # Loading simples
    with st.spinner("Executando algoritmo..."):
        resultado = solver.resolver()
        st.session_state.resultado = resultado
        st.session_state.algoritmo_executado = True
    
    st.success("Algoritmo executado com sucesso!")

def mostrar_tabela_dp_simples(solver):
    """Mostra versão simplificada da tabela DP"""
    
    if not solver.tabela_dp:
        return
    
    # Pega apenas parte da tabela para visualização
    tabela = solver.tabela_dp
    n_itens = min(len(solver.itens), 10)
    n_pesos = min(len(tabela[0]) if len(tabela) > 0 else 0, 20)
    
    if n_itens > 0 and n_pesos > 0:
        # Cria matriz para visualização
        z_values = []
        y_labels = ["(vazio)"]
        
        # Adiciona rótulos dos itens
        for i in range(1, n_itens + 1):
            if i <= len(solver.itens):
                y_labels.append(solver.itens[i-1].nome[:15])
        
        # Cria valores da matriz
        for i in range(min(len(tabela), n_itens + 1)):
            row = []
            for w in range(0, n_pesos, max(1, n_pesos // 15)):
                if w < len(tabela[i]):
                    row.append(tabela[i][w])
                else:
                    row.append(0)
            z_values.append(row)
        
        # Rótulos do eixo X (pesos)
        x_labels = [f"{w/10:.1f}" for w in range(0, n_pesos, max(1, n_pesos // 15))]
        
        # Cria heatmap
        fig = go.Figure(data=go.Heatmap(
            z=z_values,
            x=x_labels,
            y=y_labels,
            colorscale='Blues',
            showscale=True,
            colorbar=dict(title="Utilidade")
        ))
        
        fig.update_layout(
            title="Tabela de Programação Dinâmica",
            xaxis_title="Peso (kg)",
            yaxis_title="Itens",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True, key=f"dp_table_{incrementar_contador()}")

def mostrar_resultados_analises():
    """Mostra resultados e análises simplificados"""
    
    if not st.session_state.algoritmo_executado or not st.session_state.resultado:
        st.warning("Execute o algoritmo primeiro para ver os resultados")
        return
    
    resultado = st.session_state.resultado
    solver = st.session_state.solver
    stats = solver.obter_estatisticas()
    
    st.subheader("Resultados da Otimização")
    
    # Métricas principais
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Utilidade Máxima", resultado['utilidade_maxima'])
    
    with col2:
        st.metric("Peso Usado", f"{stats['peso_total']:.1f}kg")
    
    with col3:
        st.metric("Eficiência", f"{stats['utilizacao_capacidade']:.1f}%")
    
    with col4:
        st.metric("Itens Selecionados", stats['numero_itens'])
    
    # Itens na Bagagem Otimizada
    if resultado['itens_selecionados']:
        st.subheader("Itens na Bagagem Otimizada")
        
        df_resultado = pd.DataFrame([
            {
                'Item': item.nome,
                'Peso (kg)': f"{item.peso_display():.1f}",
                'Utilidade': item.utilidade,
                'Categoria': item.categoria
            }
            for item in resultado['itens_selecionados']
        ])
        
        st.dataframe(df_resultado, use_container_width=True, hide_index=True)
        
        # Utilidade dos Itens Selecionados
        st.subheader("Utilidade dos Itens Selecionados")
        fig_bar = px.bar(
            df_resultado, 
            x='Item', 
            y='Utilidade',
            title="Utilidade dos Itens Selecionados"
        )
        fig_bar.update_xaxes(tickangle=45)
        st.plotly_chart(fig_bar, use_container_width=True, key=f"bar_chart_{incrementar_contador()}")
        
        # Análise de Resultados
        st.subheader("Análise de Resultados")
        
        # Resumo da Otimização
        st.subheader("Resumo da Otimização")
        st.success(f"""
        **Resultado Final:**
        - {stats['numero_itens']} itens foram selecionados
        - {stats['peso_total']:.1f}kg de {solver.capacidade_kg}kg utilizados ({stats['utilizacao_capacidade']:.1f}%)
        - {stats['utilidade_total']} pontos de utilidade total
        - {stats['capacidade_restante']:.1f}kg de espaço restante
        """)
        
        # Itens Incluídos e Não Incluídos
        st.subheader("Itens Incluídos e Não Incluídos")
        
        # Separa itens incluídos e não incluídos
        itens_incluidos = resultado['itens_selecionados']
        todos_itens_considerados = []
        
        # Reconstrói lista de todos os itens considerados
        for item in solver.itens:
            item_original = Item(
                item.nome,
                item.peso_original if hasattr(item, 'peso_original') else item.peso / 10,
                item.utilidade,
                item.categoria
            )
            todos_itens_considerados.append(item_original)
        
        # Identifica itens não incluídos
        nomes_incluidos = {item.nome for item in itens_incluidos}
        itens_nao_incluidos = [item for item in todos_itens_considerados if item.nome not in nomes_incluidos]
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("**Itens Incluídos**")
            if itens_incluidos:
                df_incluidos = pd.DataFrame([
                    {
                        'Item': item.nome,
                        'Peso (kg)': f"{item.peso_display():.1f}",
                        'Utilidade': item.utilidade,
                        'Razão U/P': f"{item.razao_utilidade_peso():.1f}"
                    }
                    for item in itens_incluidos
                ])
                st.dataframe(df_incluidos, hide_index=True)
        
        with col2:
            st.markdown("**Itens Não Incluídos**")
            if itens_nao_incluidos:
                df_nao_incluidos = pd.DataFrame([
                    {
                        'Item': item.nome,
                        'Peso (kg)': f"{item.peso:.1f}",
                        'Utilidade': item.utilidade,
                        'Razão U/P': f"{item.razao_utilidade_peso():.1f}"
                    }
                    for item in itens_nao_incluidos
                ])
                st.dataframe(df_nao_incluidos, hide_index=True)
            else:
                st.success("Todos os itens foram incluídos!")
        
        # Observações sobre a Decisão
        st.subheader("Observações sobre a Decisão")
        
        if stats['utilizacao_capacidade'] >= 95:
            st.info("Excelente utilização da capacidade - quase sem desperdício")
        elif stats['utilizacao_capacidade'] > 70:
            st.info("Boa utilização do espaço disponível")
        else:
            st.warning("Espaço subutilizado - considere incluir mais itens")
        
        # Por que alguns itens não foram incluídos
        with st.expander("Por que alguns itens não foram incluídos?"):
            st.write("""
            **O algoritmo Knapsack com Programação Dinâmica encontra a solução ÓTIMA**, mas isso não significa incluir sempre os itens com maior razão utilidade/peso. Principais motivos:
            
            **1. Restrição de Peso Total**
            - Alguns itens podem ser muito pesados para o espaço restante
            - O algoritmo prioriza combinações que maximizam a utilidade total
            
            **2. Complementaridade**  
            - Dois itens menores podem ser mais valiosos que um item grande
            - O algoritmo considera todas as combinações possíveis
            
            **3. Eficiência da Combinação**
            - Um item com razão U/P menor pode "completar" melhor o espaço
            - O objetivo é utilidade total máxima, não razão individual máxima
            
            **4. Programação Dinâmica vs Algoritmo Ganancioso**
            - Ganancioso: sempre pega item com maior razão U/P que cabe
            - DP: avalia se é melhor incluir ou não cada item considerando futuras possibilidades
            """)
        
        # Comparar com Outro Tipo de Bagagem
        if st.button("Comparar com Outro Tipo de Bagagem"):
            comparar_bagagens(solver)

def comparar_bagagens(solver_atual):
    """Compara com o outro tipo de bagagem"""
    
    capacidade_atual = solver_atual.capacidade_kg
    capacidade_alternativa = 23 if capacidade_atual == 10 else 10
    tipo_alternativo = "Despacho (23kg)" if capacidade_atual == 10 else "Mão (10kg)"
    
    # Cria solver alternativo
    solver_alt = KnapsackSolver(capacidade_alternativa)
    
    # Adiciona os mesmos itens originais
    for item in solver_atual.itens:
        item_original = Item(
            item.nome,
            item.peso_original if hasattr(item, 'peso_original') else item.peso / 10,
            item.utilidade,
            item.categoria
        )
        solver_alt.adicionar_item(item_original)
    
    resultado_alt = solver_alt.resolver()
    stats_alt = solver_alt.obter_estatisticas()
    
    st.subheader(f"Comparação com Bagagem de {tipo_alternativo}")
    
    # Tabela comparativa
    df_comparacao = pd.DataFrame({
        'Métrica': ['Utilidade', 'Peso Usado (kg)', 'Eficiência (%)', 'Itens'],
        f'Atual ({capacidade_atual}kg)': [
            solver_atual.obter_estatisticas()['utilidade_total'],
            f"{solver_atual.obter_estatisticas()['peso_total']:.1f}",
            f"{solver_atual.obter_estatisticas()['utilizacao_capacidade']:.1f}",
            solver_atual.obter_estatisticas()['numero_itens']
        ],
        f'{tipo_alternativo}': [
            resultado_alt['utilidade_maxima'],
            f"{stats_alt['peso_total']:.1f}",
            f"{stats_alt['utilizacao_capacidade']:.1f}",
            stats_alt['numero_itens']
        ]
    })
    
    st.dataframe(df_comparacao, hide_index=True)

def main():
    """Função principal da aplicação"""
    
    # Header estilizado
    criar_header()
    
    # Configurações na sidebar
    capacidade = criar_configuracao()
    
    # Criação das abas
    tab1, tab2 = st.tabs(["Simulador", "Guia de Uso"])
    
    with tab1:
        
        # Área principal do simulador
        itens_selecionados = criar_selecao_itens(capacidade)
        
        # Botão para executar algoritmo
        if itens_selecionados:
            if st.button("Executar Algoritmo Knapsack", type="primary", use_container_width=True):
                # Cria solver
                solver = KnapsackSolver(capacidade)
                for item in itens_selecionados:
                    solver.adicionar_item(item)
                
                st.session_state.solver = solver
                
                # Executa algoritmo simplificado
                executar_algoritmo(solver)
                st.session_state.mostrar_resultados = True
        
        # Botão para mostrar resultados
        if st.session_state.algoritmo_executado and not st.session_state.mostrar_resultados:
            if st.button("Visualizar Resultados e Análises", type="secondary", use_container_width=True):
                st.session_state.mostrar_resultados = True
        
        # Mostra resultados se solicitado
        if st.session_state.mostrar_resultados:
            mostrar_resultados_analises()
    
    with tab2:
        # Aba de ajuda
        criar_aba_ajuda()

if __name__ == "__main__":
    main()
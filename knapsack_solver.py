"""
Execução do problema da mochila (knapsack problem) usando programação dinâmica.
"""

class Item:
    """Representa um item que pode ser colocado na bagagem"""
    def __init__(self, nome, peso, utilidade, categoria="Geral"):
        self.nome = nome
        self.peso = peso
        self.utilidade = utilidade
        self.categoria = categoria
        self.peso_original = peso
        
    def __repr__(self):
        peso_display = self.peso_original if hasattr(self, 'peso_original') else self.peso
        return f"Item('{self.nome}', {peso_display}kg, utilidade={self.utilidade})"
    
    def razao_utilidade_peso(self):
        """Calcula a razão utilidade/peso para ordenação heurística"""
        peso_calculo = self.peso_original if hasattr(self, 'peso_original') else self.peso
        if isinstance(peso_calculo, int) and peso_calculo > 100:  # Se é em gramas
            peso_calculo = peso_calculo / 10.0  # Converte para kg
        return self.utilidade / peso_calculo if peso_calculo > 0 else 0
    
    def peso_display(self):
        """Retorna o peso para display"""
        if hasattr(self, 'peso_original'):
            return self.peso_original
        elif isinstance(self.peso, int) and self.peso > 10:
            return self.peso / 10.0
        else:
            return self.peso


class KnapsackSolver:
    """Solver para o problema da Mochila"""
    
    def __init__(self, capacidade_maxima):
        # Converte capacidade para gramas para usar como índices (inteiros)
        self.capacidade_kg = float(capacidade_maxima)
        self.capacidade = int(capacidade_maxima * 10)
        self.fator_conversao = 10  # 1kg = 10 unidades (100g cada)
        self.itens = []
        self.tabela_dp = None
        self.solucao = []
        self.historico_decisoes = []
        
    def adicionar_item(self, item):
        """Adiciona um item à lista de itens disponíveis"""
        # Cria cópia do item com peso convertido para inteiros (gramas/100)
        item_convertido = Item(
            item.nome,
            int(item.peso * self.fator_conversao),  # Converte para unidades de 100g
            item.utilidade,
            item.categoria
        )
        # Mantém referência ao peso original para display
        item_convertido.peso_original = item.peso
        self.itens.append(item_convertido)
        
    def resolver(self, callback_progresso=None):
        """
        Resolve o problema usando programação dinâmica
        callback_progresso: função chamada a cada passo para visualização
        """
        n = len(self.itens)
        W = self.capacidade
        
        # Inicializa a tabela DP
        # dp[i][w] = máxima utilidade usando os primeiros i itens com peso máximo w
        self.tabela_dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]
        self.historico_decisoes = []
        
        # Preenche a tabela DP
        for i in range(1, n + 1):
            item_atual = self.itens[i-1]
            
            for w in range(W + 1):
                # Caso 1: não incluir o item atual
                nao_incluir = self.tabela_dp[i-1][w]
                
                # Caso 2: incluir o item atual (se couber)
                incluir = 0
                if item_atual.peso <= w:
                    incluir = item_atual.utilidade + self.tabela_dp[i-1][w - item_atual.peso]
                
                # Escolhe a melhor opção
                self.tabela_dp[i][w] = max(nao_incluir, incluir)
                
                # Registra a decisão para visualização
                decisao = {
                    'item_index': i-1,
                    'peso_disponivel': w,
                    'item': item_atual,
                    'nao_incluir': nao_incluir,
                    'incluir': incluir if item_atual.peso <= w else "Não cabe",
                    'escolha': self.tabela_dp[i][w],
                    'incluiu_item': incluir > nao_incluir and item_atual.peso <= w
                }
                self.historico_decisoes.append(decisao)
                
                # Callback
                if callback_progresso:
                    callback_progresso(i, w, decisao)
        
        # Reconstrói a solução ótima
        self._reconstruir_solucao()
        
        return {
            'utilidade_maxima': self.tabela_dp[n][W],
            'peso_total': sum(item.peso for item in self.solucao),
            'itens_selecionados': self.solucao,
            'tabela_dp': self.tabela_dp
        }
    
    def _reconstruir_solucao(self):
        """Reconstrói quais itens foram selecionados na solução ótima"""
        self.solucao = []
        
        if not self.tabela_dp or len(self.tabela_dp) == 0:
            return
            
        n = len(self.itens)
        w = self.capacidade
        
        for i in range(n, 0, -1):
            # Se o valor mudou da linha anterior, o item foi incluído
            if w >= 0 and i < len(self.tabela_dp) and w < len(self.tabela_dp[i]):
                if self.tabela_dp[i][w] != self.tabela_dp[i-1][w]:
                    item_selecionado = self.itens[i-1]
                    self.solucao.append(item_selecionado)
                    w -= item_selecionado.peso
        
        # Reverte para ordem original
        self.solucao.reverse()
    
    def obter_estatisticas(self):
        """Retorna estatísticas da solução atual"""
        if not hasattr(self, 'solucao') or not self.solucao:
            return {
                'peso_total': 0.0,
                'utilidade_total': 0,
                'utilizacao_capacidade': 0.0,
                'numero_itens': 0,
                'capacidade_restante': self.capacidade_kg
            }
            
        # Calcula peso total em kg (usando peso original quando disponível)
        peso_total_kg = sum(item.peso_display() for item in self.solucao)
        utilidade_total = sum(item.utilidade for item in self.solucao)
        utilizacao_capacidade = (peso_total_kg / self.capacidade_kg) * 100 if self.capacidade_kg > 0 else 0
        
        return {
            'peso_total': peso_total_kg,
            'utilidade_total': utilidade_total,
            'utilizacao_capacidade': utilizacao_capacidade,
            'numero_itens': len(self.solucao),
            'capacidade_restante': self.capacidade_kg - peso_total_kg
        }
    
    def imprimir_tabela_dp(self):
        """Imprime a tabela de programação dinâmica"""
        if not self.tabela_dp:
            print("Nenhuma solução calculada ainda.")
            return
            
        n = len(self.itens)
        W = self.capacidade
        
        print("\n" + "="*80)
        print("TABELA DE PROGRAMAÇÃO DINÂMICA")
        print("="*80)
        print("Linhas: itens (0 = nenhum item)")
        print("Colunas: capacidade de peso disponível")
        print("Valores: máxima utilidade possível\n")
        
        # Cabeçalho com pesos
        # Cabeçalho com pesos (mostra em kg para legibilidade)
        print("Item\\Peso", end="")
        cols_mostrar = min(W + 1, 21)
        for w in range(0, cols_mostrar, 5):  # Mostra a cada 0.5kg
            peso_kg = w / self.fator_conversao
            print(f"{peso_kg:4.1f}", end="")
        if W > 20:
            print("  ...")
        else:
            print()
        
        # Linha sem itens
        print(f"{'(nenhum)':8s}", end="")
        for w in range(0, cols_mostrar, 5):
            if w < len(self.tabela_dp[0]):
                print(f"{self.tabela_dp[0][w]:4d}", end="")
        if W > 20:
            print("  ...")
        else:
            print()
        
        # Linhas com itens
        for i in range(1, min(n + 1, 11)):  # Limita a 10 itens para legibilidade
            nome_item = self.itens[i-1].nome[:8]
            print(f"{nome_item:8s}", end="")
            for w in range(0, cols_mostrar, 5):
                if i < len(self.tabela_dp) and w < len(self.tabela_dp[i]):
                    print(f"{self.tabela_dp[i][w]:4d}", end="")
            if W > 20:
                print("  ...")
            else:
                print()
        
        if n > 10:
            print("...")
        
        print("="*80)
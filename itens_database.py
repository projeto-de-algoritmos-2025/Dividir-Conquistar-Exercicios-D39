"""
Base de dados de itens de viagem para o simulador de bagagem
Cada item possui: nome, peso (kg), utilidade (1-10), categoria
"""

from knapsack_solver import Item

def obter_itens_viagem():
    """Retorna lista de itens de viagem com peso e utilidade realistas"""
    
    itens = [
        # Eletrônicos e Acessórios
        Item("Smartphone", 0.2, 10, "Eletrônicos"),
        Item("Carregador de celular", 0.3, 9, "Eletrônicos"),
        Item("Power bank", 0.4, 8, "Eletrônicos"),
        Item("Notebook", 2.2, 9, "Eletrônicos"),
        Item("Carregador do notebook", 0.6, 8, "Eletrônicos"),
        Item("Câmera digital", 0.8, 7, "Eletrônicos"),
        Item("Fones de ouvido", 0.2, 8, "Eletrônicos"),
        Item("Adaptador universal", 0.1, 7, "Eletrônicos"),
        Item("Tablet", 0.5, 6, "Eletrônicos"),
        Item("Kindle/E-reader", 0.3, 7, "Eletrônicos"),
        
        # Roupas
        Item("Camiseta básica", 0.2, 8, "Roupas"),
        Item("Calça jeans", 0.6, 7, "Roupas"),
        Item("Shorts", 0.3, 6, "Roupas"),
        Item("Roupa íntima (conjunto)", 0.1, 9, "Roupas"),
        Item("Meias (3 pares)", 0.2, 8, "Roupas"),
        Item("Pijama", 0.4, 6, "Roupas"),
        Item("Casaco/Jaqueta", 0.8, 7, "Roupas"),
        Item("Vestido casual", 0.3, 6, "Roupas"),
        Item("Camisa social", 0.3, 5, "Roupas"),
        Item("Suéter", 0.5, 6, "Roupas"),
        
        # Calçados
        Item("Tênis esportivo", 0.8, 8, "Calçados"),
        Item("Sandália", 0.4, 6, "Calçados"),
        Item("Sapato social", 0.6, 5, "Calçados"),
        Item("Chinelo", 0.2, 7, "Calçados"),
        Item("Bota de trilha", 1.2, 7, "Calçados"),
        
        # Higiene e Cuidados Pessoais
        Item("Kit higiene básico", 0.5, 10, "Higiene"),
        Item("Escova de dente", 0.05, 9, "Higiene"),
        Item("Pasta de dente", 0.1, 9, "Higiene"),
        Item("Desodorante", 0.2, 8, "Higiene"),
        Item("Shampoo (100ml)", 0.1, 7, "Higiene"),
        Item("Protetor solar", 0.2, 8, "Higiene"),
        Item("Medicamentos básicos", 0.3, 9, "Higiene"),
        Item("Óculos de sol", 0.1, 7, "Higiene"),
        Item("Perfume pequeno", 0.1, 5, "Higiene"),
        
        # Documentos e Dinheiro
        Item("Passaporte", 0.05, 10, "Documentos"),
        Item("Carteira c/ documentos", 0.1, 10, "Documentos"),
        Item("Passagens impressas", 0.02, 8, "Documentos"),
        Item("Cartão de crédito", 0.01, 9, "Documentos"),
        Item("Dinheiro em espécie", 0.05, 8, "Documentos"),
        
        # Entretenimento
        Item("Livro físico", 0.4, 6, "Entretenimento"),
        Item("Revista", 0.1, 4, "Entretenimento"),
        Item("Baralho", 0.1, 5, "Entretenimento"),
        Item("Guia de viagem", 0.3, 7, "Entretenimento"),
        
        # Acessórios de Viagem
        Item("Travesseiro de pescoço", 0.3, 8, "Conforto"),
        Item("Máscara para dormir", 0.05, 6, "Conforto"),
        Item("Protetor auricular", 0.02, 6, "Conforto"),
        Item("Cobertor de viagem", 0.5, 5, "Conforto"),
        Item("Necessaire", 0.2, 7, "Organização"),
        Item("Sacos organizadores", 0.1, 8, "Organização"),
        Item("Cadeado para bagagem", 0.1, 6, "Segurança"),
        
        # Itens de Emergência
        Item("Lanterna pequena", 0.2, 7, "Emergência"),
        Item("Canivete multiuso", 0.1, 6, "Emergência"),
        Item("Kit primeiros socorros", 0.4, 8, "Emergência"),
        
        # Comida e Bebida
        Item("Barra de cereal", 0.05, 5, "Alimentação"),
        Item("Garrafa d'água vazia", 0.2, 8, "Alimentação"),
        Item("Lanche para viagem", 0.3, 6, "Alimentação"),
        Item("Café instantâneo", 0.1, 4, "Alimentação"),
        
        # Itens Específicos por Destino
        Item("Roupa de banho", 0.2, 6, "Praia/Piscina"),
        Item("Chapéu/Boné", 0.1, 6, "Sol"),
        Item("Guarda-chuva compacto", 0.4, 7, "Chuva"),
        Item("Roupas térmicas", 0.4, 7, "Frio"),
        
        # Trabalho/Estudo
        Item("Caderno e canetas", 0.3, 6, "Trabalho"),
        Item("Documentos de trabalho", 0.2, 7, "Trabalho"),
        Item("Mouse sem fio", 0.1, 5, "Trabalho"),
        
        # Presentes e Souvenirs
        Item("Presente pequeno", 0.5, 4, "Presentes"),
        Item("Espaço para souvenirs", 1.0, 3, "Souvenirs"),
        
        # Itens de Luxo/Não Essenciais
        Item("Joias/Relógio", 0.1, 3, "Luxo"),
        Item("Maquiagem completa", 0.6, 4, "Beleza"),
        Item("Secador de cabelo", 0.8, 3, "Beleza"),
        Item("Ferro de passar pequeno", 1.0, 2, "Conveniência")
    ]
    
    return itens

def obter_itens_por_categoria(categoria=None):
    """Filtra itens por categoria específica"""
    todos_itens = obter_itens_viagem()
    
    if categoria is None:
        return todos_itens
    
    return [item for item in todos_itens if item.categoria == categoria]

def obter_categorias_disponiveis():
    """Retorna lista de todas as categorias disponíveis"""
    itens = obter_itens_viagem()
    categorias = list(set(item.categoria for item in itens))
    return sorted(categorias)

def obter_itens_essenciais():
    """Retorna apenas itens considerados essenciais (utilidade >= 8)"""
    itens = obter_itens_viagem()
    return [item for item in itens if item.utilidade >= 8]

def obter_estatisticas_itens():
    """Retorna estatísticas gerais sobre os itens disponíveis"""
    itens = obter_itens_viagem()
    
    pesos = [item.peso for item in itens]
    utilidades = [item.utilidade for item in itens]
    categorias = obter_categorias_disponiveis()
    
    return {
        'total_itens': len(itens),
        'peso_minimo': min(pesos),
        'peso_maximo': max(pesos),
        'peso_medio': sum(pesos) / len(pesos),
        'utilidade_minima': min(utilidades),
        'utilidade_maxima': max(utilidades),
        'utilidade_media': sum(utilidades) / len(utilidades),
        'total_categorias': len(categorias),
        'categorias': categorias
    }

if __name__ == "__main__":
    # Teste da base de dados
    print("=== BASE DE DADOS DE ITENS DE VIAGEM ===\n")
    
    stats = obter_estatisticas_itens()
    print(f"Total de itens: {stats['total_itens']}")
    print(f"Peso: {stats['peso_minimo']:.2f}kg - {stats['peso_maximo']:.2f}kg (média: {stats['peso_medio']:.2f}kg)")
    print(f"Utilidade: {stats['utilidade_minima']} - {stats['utilidade_maxima']} (média: {stats['utilidade_media']:.1f})")
    print(f"Categorias ({stats['total_categorias']}): {', '.join(stats['categorias'])}")
    
    print("\n=== ITENS ESSENCIAIS (Utilidade >= 8) ===")
    essenciais = obter_itens_essenciais()
    for item in essenciais:
        print(f"{item.nome:25s} | {item.peso:4.1f}kg | Utilidade: {item.utilidade} | {item.categoria}")
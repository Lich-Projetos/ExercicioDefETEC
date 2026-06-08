# Sistema de Gerenciamento para uma Loja de Games
# Desenvolvido com apoio de Inteligência Artificial

# 1. Estrutura de Armazenamento (Listas Paralelas)
nomes = []
categorias = []
quantidades = []
precos = []


# --- FUNÇÕES ---

def cadastrar_produto(nome, categoria, quantidade, preco):
    """Adiciona as informações do produto nas respectivas listas."""
    nomes.append(nome)
    categorias.append(categoria)
    quantidades.append(quantidade)
    precos.append(preco)
    print("\n✅ Produto cadastrado com sucesso!")


def consultar_estoque():
    """Exibe todos os produtos cadastrados."""
    print("\n--- Estoque Atual ---")
    if len(nomes) == 0:
        print("Nenhum produto cadastrado no momento.")
        return  # Encerra a função se não houver produtos

    for i in range(len(nomes)):
        print(f"Nome: {nomes[i]} | Categoria: {categorias[i]} | Qtd: {quantidades[i]} | Preço: R${precos[i]:.2f}")


def realizar_venda(nome_produto, qtd_vendida):
    """Busca o produto e deduz a quantidade do estoque, validando a disponibilidade."""
    if nome_produto in nomes:
        indice = nomes.index(nome_produto)  # Encontra a posição do produto nas listas

        if quantidades[indice] >= qtd_vendida:
            quantidades[indice] -= qtd_vendida
            print(f"\n🛒 Venda realizada! {qtd_vendida}x '{nome_produto}' vendido(s).")
        else:
            print(f"\n❌ Erro: Estoque insuficiente. Temos apenas {quantidades[indice]} unidades disponíveis.")
    else:
        print("\n❌ Erro: Produto não encontrado no estoque.")


def calcular_total_estoque():
    """Calcula e retorna o valor financeiro total do estoque."""
    valor_total = 0
    for i in range(len(nomes)):
        valor_total += quantidades[i] * precos[i]
    return valor_total  # Função obrigatória com 'return'


def gerar_relatorio():
    """Exibe um relatório geral de produtos, quantidades, valores unitários e totais."""
    print("\n--- Relatório Geral ---")
    if len(nomes) == 0:
        print("O estoque está vazio.")
        return

    for i in range(len(nomes)):
        print(f"Produto: {nomes[i]} | Qtd Disponível: {quantidades[i]} | Valor Unitário: R${precos[i]:.2f}")

    total_financeiro = calcular_total_estoque()
    qtd_total_itens = sum(quantidades)

    print("-" * 30)
    print(f"Quantidade total de produtos (itens físicos): {qtd_total_itens}")
    print(f"Valor total do estoque: R${total_financeiro:.2f}")


def buscar_produto(nome_pesquisa):
    """Verifica se um produto existe na lista e informa o usuário."""
    encontrado = False
    for nome in nomes:
        # Deixa tudo em minúsculo para facilitar a busca
        if nome.lower() == nome_pesquisa.lower():
            encontrado = True
            break

    if encontrado:
        print("\n✅ Produto encontrado!")
    else:
        print("\n❌ Produto não encontrado.")


def exibir_menu():
    """Imprime o menu interativo na tela."""
    print("\n" + "*" * 32)
    print("LOJA DE GAMES".center(32))
    print("*" * 32)
    print("1 - Cadastrar Produto")
    print("2 - Consultar Estoque")
    print("3 - Realizar Venda")
    print("4 - Relatório Geral")
    print("5 - Buscar Produto")
    print("0 - Encerrar Sistema")
    print("*" * 32)


# --- PROGRAMA PRINCIPAL ---

while True:
    exibir_menu()
    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        nome_input = input("Nome do produto: ")
        cat_input = input("Categoria: ")
        qtd_input = int(input("Quantidade em estoque: "))
        preco_input = float(input("Preço unitário: R$"))
        # Chamando a função com parâmetros
        cadastrar_produto(nome_input, cat_input, qtd_input, preco_input)

    elif opcao == '2':
        consultar_estoque()

    elif opcao == '3':
        nome_venda = input("Digite o nome do produto para venda: ")
        qtd_venda = int(input("Quantidade a vender: "))
        realizar_venda(nome_venda, qtd_venda)

    elif opcao == '4':
        gerar_relatorio()

    elif opcao == '5':
        busca = input("Digite o nome do produto que deseja buscar: ")
        buscar_produto(busca)

    elif opcao == '0':
        print("\nEncerrando o sistema... Até logo!")
        break  # Quebra o loop while e encerra

    else:
        print("\nOpção inválida. Tente novamente.")

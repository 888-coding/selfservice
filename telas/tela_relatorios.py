import time
from datetime import date
from services.services_relatorios import serviceRelatorioVendasDiario
from services.services_relatorios import serviceRelatorioVendasMensal
from rich import print as rprint
from rich.console import Console
from rich.table import Table
from utils import limpar_tela


def telaRelatorios():
    while True:
        limpar_tela()
        print("RELATORIOS")
        print("==========")
        print("1. VENDAS DIÁRIO")
        print("2. VENDAS MENSAL")
        print("3. POR PRODUTO")
        print("0. SAIR")

        opcao = input("> Opção : ")
        if opcao == "1":
            telaVendasDiario()
        elif opcao == "2":
            telaRelatorioMensal()
        elif opcao == "3":
            telaRelatorioPorProduto()
        elif opcao == "0":
            break
        else:
            print("\nX ERRO ! OPÇÃO INVÁLIDA")
            time.sleep(2.0)

def telaVendasDiario():
    while True:
        limpar_tela()
        console = Console()
        print("\nRELATÓRIO DE VENDAS DIÁRIO")
        print("==========================")
        print("1. HOJE")
        print("2. DATA ESPECIFICA")
        print("0. SAIR")
        
        opcao = console.input("[green]OPÇÃO : [/]")
        
        # HOJE
        if opcao == "1":
            limpar_tela()
            print("RELATORIO DE VENDAS DIÁRIO")
            print("==========================")
            print("DATA DE HOJE : ")
            hoje = date.today()
            data_escolhida = hoje.strftime("%Y-%m-%d")
            print(f"data de hoje : {data_escolhida} ")

            time.sleep(1.5)
            # Chamada da funcao
            dados = serviceRelatorioVendasDiario(data_escolhida)
            # Chamada da funcao
            imprimirVendasDiario(dados)
        # DATA ESPECIFICA
        elif opcao == "2":
            limpar_tela()
            print("RELATORIO DE VENDAS DIÁRIO")
            print("==========================")
            print("DATA ESPECÍFICA")
            dia = input("> Dia: ").zfill(2)
            mes = input("> Mês: ").zfill(2)
            ano = input("> Ano: ")
            data_escolhida = ano + "-" + mes + "-" + dia

            print(data_escolhida)
            time.sleep(1.5)
            # Chamada da funcao
            dados = serviceRelatorioVendasDiario(data_escolhida)
            # Chamada da funcao
            imprimirVendasDiario(dados)
        elif opcao == "0":
            break
        else:
            print("X ERRO ! OPÇÃO INVÁLIDA")
            time.sleep(2.0)

# Imprimir Relatorio Diario 
def imprimirVendasDiario(dados):
    dados = dados 
    limpar_tela()
    # Calculo do valor total do dia
    valor_total = 0  
    for dado in dados:
        valor_total = valor_total + int(dado['totalValue'])
    rprint(f"\nValor total do dia : [green]{(valor_total/100):.2f}[/green]\n")
    # Print dos pedidos
    for dado in dados:
        print("----------------------------------------------\n")
        print(f"Pedido : {dado['idSelling']} - Desconto : {dado['discount']} Total : {dado['totalValue']/100:.2f}")
        detalhes = dado['detalhe']
        table = Table()
        # Codigo produto 
        table.add_column("Codigo", justify="left", style="cyan", no_wrap=True)
        # Nome do Produto 
        table.add_column("Nome do produto", justify="left", style="magenta")
        # Preco 
        table.add_column("Preço", justify="right", style="green")
        # Quantidade 
        table.add_column("Quantidade", justify="right")

        for detalhe in detalhes:
            #print(f"Produto : {detalhe['productCode']} - {detalhe['productName']} Preco: {detalhe['productPrize']/100:.2f} Qte: {detalhe['productQuantity']}")
            varCodigoProduto = f"{detalhe['productCode']}"
            varNomeProduto = f"{detalhe['productName']}"

            varPrecoProduto = f"{detalhe['productPrize']/100:.2f}"
            varQuantidadeProduto = f"{detalhe['productQuantity']}"
            table.add_row(varCodigoProduto, varNomeProduto, varPrecoProduto, varQuantidadeProduto)
        print("")
        console = Console()
        console.print(table)

    input("Continuar ... ")

def telaRelatorioMensal():
    limpar_tela()
    print("Relatorio Mensal")
    print("----------------")
    mes = input("Digite o mes : ").zfill(2)
    ano = input("Digite o ano : ")
    # Criando lista 
    listaDados = []
    listaDados.append(mes)
    listaDados.append(ano)
    # Chamar função de procurar dados
    dados = serviceRelatorioVendasMensal(listaDados)
    console = Console()
    table = Table()

    if dados:
        console.print("[green]Dados recebidos[/]")
        time.sleep(3.0)
        limpar_tela()
        # Chamada da função : Imprimir dados relatorio mensal
        imprimirTelaRelatorioMensal(dados)

    else:
        print("Não foi encontrado nada")

def imprimirTelaRelatorioMensal(dados):
    dados = dados
    
    # O que no 'dados':
    # 0. idSelling
    # 1. discount
    # 2. totalValue
    # 3. sellingDate
    # 4. detalhe
    #       - 0. id
    #       - 1. productId
    #       - 2. productCode
    #       - 3. productName
    #       - 4. productPrice
    #       - 5. productQuantity

    console = Console() 
    for dado in dados :
        console.print(f"[green]Data:[/] {dado['sellingDate']}")
        console.print(f"[green]Numero:[/] {dado['idSelling']}")
        console.print(f"[green]Desconto de:[/] {dado['discount']}")
        console.print(f"[green]Valor final:[/] {dado['totalValue']/100:.2f}")

        detalhes = dado['detalhe']

        for detalhe in detalhes:
            console.print(f"[green]- Produto :[/]{detalhe['productCode']} - {detalhe['productName']} X [green]{detalhe['productQuantity']}[/] ({detalhe['productPrice']/100:.2f})")

        print("\n")
    input("Digite para continuar ... ")

def telaRelatorioPorProduto():
    limpar_tela()
    console = Console()
    console.print("[green]Relatorio de vendas por produto[/]")

    codigo_produto = input("Codigo produto : ")
    console.print("Periodo inicial :")
    dia_inicial = input("Dia: ").zfill(2)
    mes_inicial = input("Mês: ").zfill(2)
    ano_inicial = input("Ano: ")
    data_inicial = ano_inicial + "-" + mes_inicial + "-" + dia_inicial
    console.print(f"[green]Data Inicial :[/] {data_inicial}")
    console.print("Periodo final :")
    dia_final = input("Dia: ").zfill(2)
    mes_final = input("Mês: ").zfill(2)
    ano_final = input("Ano: ")
    data_final = ano_final + "-" + mes_final + "-" + dia_final
    console.print(f"[green]Data Final : [/]{data_final}")
    input("continue...")

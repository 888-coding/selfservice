import os
import time
from services.services_produtos import alterar_produto_nome, procurar_todos_produtos, alterar_produto_preco, inativar_produto, reativar_produto_listarProdutosInativos, reativar_produto_inativar
from services.services_produtos import adicionar_produto
from services.services_produtos import procurar_codigo
from rich.console import Console
from rich.table import Table

def telaProdutos():
    while True:
        os.system("clear")
        console = Console()
        print("SISTEMA SELFSERVICE -- PRODUTOS")
        print("-------------------------------")
        print("1. Cadastrar")
        print("2. Consultar")
        print("3. Alterar")
        print("4. Inativar")
        print("5. Reativar")
        print("0. Voltar")
        opcao = console.input("[green]> OPÇÃO: [/]")
        if opcao == "1":
            tela_cadastrar_produto()
        elif opcao == "2":
            tela_consultar_produtos()
        elif opcao == "3":
            telaAlterarProduto()
        elif opcao == "4":
            tela_inativar_produto()
        elif opcao == "5":
            tela_reativar_produto()
        elif opcao == "0":
            break
        else:
            console.input("[red blink]Opção inválida ... Pressione enter para continuar[/]")

def telaAlterarProduto():
    while True:
        os.system("clear")
        console = Console()
        print("ALTERAR PRODUTO")
        print("---------------")
        console.print("[green]1.[/] ALTERAR NOME")
        console.print("[green]2.[/] ALTERAR PREÇO")
        console.print("[green]0.[/] VOLTAR")

        opcao = console.input("\n> Opção : ")

        if opcao == "1":
            tela_alterar_nome_produto()
        elif opcao == "2":
            tela_alterar_preco_produto()
        elif opcao == "0":
            break
        else:
            console.input("[red]Digite uma opcao correta![/]")


def tela_cadastrar_produto():
    while True:
        os.system("clear")
        console = Console()
        print("CADASTRO - PRODUTO")
        print("------------------")
        while True:
            codigo_produto = input("Codigo do produto : ")
            if not codigo_produto:
                console.input("[red]Erro.. favor digitar correto[/]")
            else:
                print(f"O codigo digitado é : {codigo_produto} ")
                console.input("[green]Digite enter para continuar ...[/]")
                break
        while True:
            nome_produto = input("Nome do produto : ")
            if not nome_produto:
                console.input("[red]Erro .. favor digitar correto[/]")
            else:
                print(f"O nome digitado é : {nome_produto} ")
                console.input("[green]Digite enter para continuar ...[/]")
                break
        while True:
            preco_produto = input("Preço do produto : ")
            if not preco_produto:
                console.input("[red]Erro.. favor digitar correto[/]")
            else:
                print(f"O preço digitado é : {preco_produto}")
                console.input("[green]Digite enter para continuar ...[/]")
                break

        print(f"CODIGO : {codigo_produto} - NOME: {nome_produto} - PREÇO : {preco_produto}")
        console.input("[green]Digite enter para continuar ...[/]")
        dados = [codigo_produto, nome_produto, preco_produto]
        adicionar_produto(dados)

        console.print("\n[green blink]Adicionado com sucesso[/]")
        time.sleep(3)
        break



def tela_consultar_produtos():
        while True:
            os.system("clear")
            print("Consulta de produtos")
            print("--------------------")
            dados = procurar_todos_produtos()
            if dados is None:
                input("Nao tem dados")
            else:
                table = Table()
                table.add_column("ID", style="magenta")
                table.add_column("Codigo", style="magenta")
                table.add_column("Nome", style="magenta")
                table.add_column("Preço", justify="right", style="green")
                table.add_column("Ativo/Inativo")

                for dado in dados :
                    # Lista 
                    # 1. id 
                    # 2. codigo 
                    # 3. Nome
                    # 4. Preco 
                    # 5. Ativo/Inativo
                    varIdProduto = f"{dado[0]}"
                    varCodigoProduto = f"{dado[1]}"
                    varNomeProduto = f"{dado[2]}"
                    varPrecoProduto = f"{dado[3]/100:.2f}"
                    varAtivoInativoProduto = f"{dado[4]}"
                    table.add_row(varIdProduto,varCodigoProduto, varNomeProduto, varPrecoProduto, varAtivoInativoProduto)

                console = Console()
                console.print(table)

            input("Fim da lista")
            break

def tela_alterar_nome_produto():
    while True:
        os.system("clear")
        console = Console()
        print('Alterar Nome do produto')
        print('-----------------------\n')
        input_codigo = console.input('[green]Digite o codigo para procurar : [/]')

        # Aqui precisa procurar codigo
        console.print(f"[green]Você está procurando o codigo : {input_codigo}[/]")
        dados, founded = procurar_codigo(input_codigo)

        if founded :
            id = dados[0]
            codigo = dados[1]
            nome_inicial = dados[2]

            print("\nFoi encontrado o codigo")
            print(f"Codigo: {codigo}")
            print(f"Nome: {nome_inicial}\n\n")

            while True:
                nome_alterado = console.input("[green]Alterar o nome para : [/]")
                if nome_alterado == None:
                    console.input("[red]Erro.. Pressione enter[/]")
                else:
                    break

            print(f"Nome antigo : {nome_inicial} ")
            print(f"Nome alterado : {nome_alterado} ")

            # Aqui atualizar o nome no BD
            resultado = alterar_produto_nome(id, nome_alterado)
            console.print("[green blink]Atualizado ! ...[/]")
            time.sleep(2)
        else:
            console.print('[red blink]Nao foi encontrado valor[/]')
            console.input('[green]Digite algo para continuar ...[/]')
            break
        break

def tela_alterar_preco_produto():
    while True:
        os.system("clear")
        console = Console()
        print("ALTERAR PREÇO DO PRODUTO")
        print("------------------------")
        input_codigo = input("Codigo do produto : (zero para sair)")

        # Aqui vai procurar o codigo se existe
        dados , founded = procurar_codigo(input_codigo) 
        id = dados[0]
        founded = True
        if input_codigo == '0':
            break
        else:
            # Se existe aqui
            if founded :
                input("Achamos o codigo , cotinue com enter ..")
                preco_novo = input("Digite o valor novo : ")
                # Alterar o preco do produto aqui
                alterar_produto_preco(id, preco_novo)
                console.print("[green]Atualizado com sucesso ...[/]")
                time.sleep(2)

                break
            # Se não existe aqui
            else:
                console.input("[red]Não foi encontrado ... [/]\n")

def tela_inativar_produto():
    while True:
        os.system("clear")
        print("INATIVAR PRODUTO")
        print("----------------")
        input_codigo = input("Digite o codigo para inativar (zero para sair) :  ")

        if input_codigo == "0":
            break
        else:
            # Aqui procura o codigo produto
            dados, founded  = procurar_codigo(input_codigo)
            if founded :
                # Aqui Achou o produto
                id = dados[0]
                os.system("clear")
                print(f"Codigo do produto : {input_codigo}")
                print("--------------------------------")
                input("Codigo achado ! ")
                print(dados)
                print("\nInativando ..")
                time.sleep(3)
                inativar_produto(id)

            else:
                # Aqui não achou o produto
                print("Não foi encontrado !")
                print("Retornando ... ")
                time.sleep(3)

def tela_reativar_produto():
    os.system("clear")
    console = Console()
    console.print("[green]Reativar produto[/]")
    print("----------------")
    print("> Lista dos inativos")
    dados = reativar_produto_listarProdutosInativos()
    
    if dados:
        for dado in dados :
            print(dado)
    else:
        console.print("[red]Não tem produtos inativos[/]")
    
    input("\n\n > Fim da lista")
    opcao = input("Deseja ativar algum produto ? (s/n)").upper()
    if opcao == "N":
        print("Voltanado ao menu ..")
        time.sleep(2)
    else:
        print("> Inativar qual codigo")
        time.sleep(0.5)
        codigo = input("\nQual o codigo do produto : ")
        
        dado, founded = procurar_codigo(codigo) 
        
        id = dado[0]
        codigo = dado[1]
        nome = dado[2]

        print(f"Codigo : {codigo} - Nome: {nome}")
        reativar_produto_inativar(id)

        console.print(f"\n[green]Reativado o codigo {codigo}[/]")
        input("\n> Continue ...")
    

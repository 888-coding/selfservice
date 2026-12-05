# Tela Principal
import os
from telas.tela_produtos import telaProdutos
from telas.tela_relatorios import telaRelatorios
from telas.tela_vender import telaVender
from rich.console import Console
from rich.table import Table


def telaPrincipal():
    while True:
        os.system("clear")
        console = Console()
        console.print("[green]SISTEMA SELFSERVICE --- VERSÃO PRIMEIRO[/]")
        print("---------------------------------------")
        print("1. PRODUTOS ")
        print("2. VENDER")
        print("3. RELATORIOS")
        print("0. SAIR")

        input_value = console.input("[green]OPÇÃO : [/]")

        if input_value == "1":
            telaProdutos()
        elif input_value == "2":
            telaVender()
        elif input_value == "3":
            telaRelatorios()
        elif input_value == "0":
            break
        else:
            console.input("[red]Opção invlaida.. Pressione Enter[/]")

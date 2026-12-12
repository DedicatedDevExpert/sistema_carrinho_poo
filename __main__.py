from rich.console import Console
from rich.panel import Panel
from rich import print
from rich.table import Table


from classes import *

def main():
    console = Console()

    p1 = Produto('Notebook',8_500)
    p2 = Produto('Mause',250)
    p3 = Produto('Fone de Ouvido',450)

    c1 = Carrinho()
    c2 = Carrinho()
    # #c1.produtos.append(p1)
    c1 = c1 + p1
    c1 = c1 + p2
    c1 = c1 + p3
    c2 = c2 + c1



    console = Console()

    tabela = Table(
        title="🛒 CARRINHO DE COMPRAS",
        border_style="cyan",
        show_lines=True
    )

    tabela.add_column("Produto", style="bold white")
    tabela.add_column("Preço", justify="right", style="green")

    for produto in c1.produtos:
        tabela.add_row(
            produto.nome,
            formatar_dinheiro(produto.pre)
        )

    tabela.add_section()

    tabela.add_row(
        "[bold yellow]TOTAL[/bold yellow]",
        f"[bold green]{formatar_dinheiro(c1.total)}[/bold green]"
    )

    console.print(
        Panel(tabela, border_style="cyan",width=100)
    )

    #------------------------OU PODE SER COMO MOSTRA ABAIXO O CODIGO-------------------------

    # console.print(
    #     Panel(
    #         str(c1),
    #         title="[bold cyan]CARRINHO DE COMPRAS[/bold cyan]",
    #         subtitle="[bold green]Resumo da compra[/bold green]",
    #         border_style="cyan",
    #         expand=False
    #     )
    # )
    #
    # console.print(
    #     Panel(
    #         str(c2),
    #         title="[bold magenta]CARRINHO 2[/bold magenta]",
    #         border_style="magenta",
    #         expand=False
    #     )
    # )
#----------------OU PODE SER ABAIXO COMO MOSTRA-----------------

    # p1 = Produto('Notebook',8_500)
    # p2 = Produto('Mause',250)
    # p3 = Produto('Fone de Ouvido',450)
    #
    # c1 = Carrinho()
    # c2 = Carrinho()
    # #c1.produtos.append(p1)
    # c1 = c1 + p1
    # c1 = c1 + p2
    # c1 = c1 + p3
    # c2 = c2 + c1
    # print(c1)
    # print(c2)
    # # print(p1)
    # # print(p2)
    # # print(p3)

if __name__=="__main__":
    main()
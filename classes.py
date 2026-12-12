from getopt import long_has_args
from logging import setLogRecordFactory


class Produto:

   def __init__(self,nome:str,preco:float=0):
      self.nome = nome
      self.pre = preco

   def __str__(self) -> str:
       #return f'{self.nome} {self.pre} R$ {self.pre * 1.20}'
       return  f'{self.nome} {formatar_dinheiro(self.pre)}'


class Carrinho:
    def __init__(self,produtos:list= None):
        self.produtos = produtos if produtos else []

    @property
    def total(self):
        return sum(p.pre for p in self.produtos)

    def __add__(self, other):
        if isinstance(other,Produto):
            return Carrinho(self.produtos + [other])
        elif isinstance(other,Carrinho):
            return Carrinho(self.produtos + other.produtos)
        else:
            raise TypeError('Você tentou adicionar algo inválido ao carrinho')


    def __str__(self) -> str:
        linha = "\n" + "-" * 30
        itens = "\n".join(str(p) for p in self.produtos)
        return f'{itens}{linha}\nTotal: {formatar_dinheiro(self.total)}'

def formatar_dinheiro(valor:float):

    import locale
    locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
    return locale.currency(valor, grouping=True)
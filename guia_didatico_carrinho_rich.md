# Guia didático: carrinho de compras com Python e Rich

Este material explica **todas as linhas relevantes** dos dois arquivos
do projeto: `classes.py` e `main.py`. A ideia é entender primeiro a
lógica do carrinho e depois como a biblioteca **Rich** apresenta os
dados no terminal.

------------------------------------------------------------------------

# 1. Visão geral do programa

O programa tem duas responsabilidades:

-   **`classes.py`**: define os objetos `Produto` e `Carrinho`, calcula
    o total e formata os valores em reais.
-   **`main.py`**: cria os produtos, adiciona-os aos carrinhos e
    apresenta o resultado no terminal usando Rich.

Essa separação é importante: as classes cuidam das regras do programa; o
arquivo principal coordena a execução e a apresentação.

## Como os arquivos se relacionam

``` text
projeto/
├── classes.py
└── main.py
```

O `main.py` importa as classes e a função `formatar_dinheiro` que estão
em `classes.py`.

------------------------------------------------------------------------

# 2. Arquivo `classes.py`

## 2.1 Imports que aparecem no código original

``` python
from getopt import long_has_args
from logging import setLogRecordFactory
```

-   `from`: palavra reservada usada para indicar de qual módulo será
    feita uma importação.
-   `getopt`: módulo da biblioteca padrão do Python usado para
    interpretar argumentos passados pela linha de comando.
-   `long_has_args`: nome importado do módulo `getopt`.
-   `logging`: módulo da biblioteca padrão usado para registrar
    mensagens de log.
-   `setLogRecordFactory`: função relacionada à personalização dos
    registros de log.

**Atenção:** essas duas importações não são utilizadas em nenhuma outra
linha do código apresentado. Elas não participam do funcionamento do
carrinho e podem ser removidas. Não é necessário importar algo só porque
existe no Python.

## 2.2 Criando a classe `Produto`

``` python
class Produto:
```

-   `class`: palavra reservada que inicia a definição de uma classe.
-   `Produto`: nome escolhido para a classe. Por convenção, nomes de
    classes começam com letra maiúscula.
-   `:`: indica que o bloco indentado abaixo pertence à classe.

Uma classe funciona como um molde. A partir dela, podemos criar vários
objetos de produto, cada um com seu próprio nome e preço.

## 2.3 Método construtor `__init__`

``` python
def __init__(self, nome: str, preco: float = 0):
    self.nome = nome
    self.pre = preco
```

**Linha `def __init__(...)`:**

-   `def`: palavra reservada usada para definir uma função ou método.
-   `__init__`: método especial executado automaticamente quando criamos
    um objeto da classe.
-   `self`: representa o próprio objeto que está sendo criado. É por
    meio dele que acessamos e guardamos os atributos daquele objeto.
-   `nome: str`: parâmetro chamado `nome`. `: str` é uma indicação de
    tipo (*type hint*), dizendo que se espera uma string, isto é, um
    texto.
-   `preco: float = 0`: parâmetro chamado `preco`. A indicação `float`
    informa que se espera um número decimal. `= 0` define um valor
    padrão: se o preço não for informado, será usado zero.
-   `:`: inicia o bloco do método.

**Linha `self.nome = nome`:**

Cria ou define o atributo `nome` dentro do objeto e guarda nele o valor
recebido pelo parâmetro `nome`.

Por exemplo:

``` python
p1 = Produto("Notebook", 8500)
```

Nesse caso, `self.nome` recebe `"Notebook"`.

**Linha `self.pre = preco`:**

Cria o atributo `pre` no objeto e guarda nele o preço recebido. No
exemplo, `self.pre` recebe `8500`.

O nome do atributo foi abreviado para `pre` no código original. Poderia
ser `preco`, desde que a mudança fosse feita em todos os pontos que usam
esse atributo.

## 2.4 Método especial `__str__`

``` python
def __str__(self) -> str:
    # return f'{self.nome} {self.pre} R$ {self.pre * 1.20}'
    return f'{self.nome} {formatar_dinheiro(self.pre)}'
```

-   `def`: define o método.
-   `__str__`: método especial chamado quando o Python precisa
    transformar o objeto em uma representação textual legível, por
    exemplo com `str(p1)` ou `print(p1)`.
-   `self`: representa o produto atual.
-   `-> str`: indicação de que o método deve retornar uma string.
-   `:`: inicia o bloco do método.

**Linha comentada:**

``` python
# return f'{self.nome} {self.pre} R$ {self.pre * 1.20}'
```

O símbolo `#` transforma o restante da linha em comentário. Portanto,
essa instrução não é executada. Se estivesse ativa, montaria um texto
com o nome, o preço e o preço multiplicado por `1.20` (por exemplo, um
acréscimo de 20%).

**Linha ativa:**

``` python
return f'{self.nome} {formatar_dinheiro(self.pre)}'
```

-   `return`: devolve o resultado do método para quem o chamou.
-   `f'...'`: cria uma *f-string*, permitindo inserir valores ou
    expressões entre `{}`.
-   `{self.nome}`: coloca o nome do produto no texto.
-   `formatar_dinheiro(self.pre)`: chama a função `formatar_dinheiro`,
    passando o preço do produto para que ele seja apresentado como
    moeda.

Exemplo conceitual: `str(p1)` poderá produzir `Notebook R$ 8.500,00`,
dependendo da configuração de localidade do sistema.

------------------------------------------------------------------------

# 3. Classe `Carrinho`

``` python
class Carrinho:
```

Define uma nova classe chamada `Carrinho`. Cada objeto dessa classe
representa um carrinho que pode guardar produtos.

## 3.1 Construtor do carrinho

``` python
def __init__(self, produtos: list = None):
    self.produtos = produtos if produtos else []
```

**Na definição do método:**

-   `__init__`: é executado automaticamente quando criamos um carrinho.
-   `self`: representa o carrinho que está sendo criado.
-   `produtos: list`: indica que o parâmetro espera uma lista.
-   `= None`: se nenhum argumento for passado, o valor padrão será
    `None`, que representa ausência de valor.

**Na atribuição:**

``` python
self.produtos = produtos if produtos else []
```

Essa é uma expressão condicional em uma única linha, também chamada de
operador ternário.

A estrutura é:

``` python
valor_se_verdadeiro if condição else valor_se_falso
```

No caso do carrinho:

-   Se `produtos` tiver conteúdo, esse valor será atribuído a
    `self.produtos`.
-   Se `produtos` for `None` ou uma lista vazia, será atribuída uma nova
    lista vazia `[]`.

Assim, quando executamos:

``` python
c1 = Carrinho()
```

o objeto `c1` começa com `c1.produtos` igual a `[]`.

Observação: uma forma mais explícita e segura para distinguir `None` de
uma lista vazia seria `produtos if produtos is not None else []`. A
versão final ao final deste material usa essa forma.

## 3.2 Propriedade `total`

``` python
@property
def total(self):
    return sum(p.pre for p in self.produtos)
```

**Linha `@property`:**

-   `@property` é um decorador.
-   Ele permite acessar o método como se fosse um atributo, sem escrever
    parênteses.

Por isso, usamos:

``` python
c1.total
```

e não:

``` python
c1.total()
```

**Linha `def total(self):`**

Define o método que calcula a soma dos preços de todos os produtos
guardados no carrinho.

**Linha `return sum(p.pre for p in self.produtos)`:**

Vamos separar essa expressão:

-   `return`: devolve o resultado.
-   `sum(...)`: função nativa do Python que soma os valores recebidos.
-   `for p in self.produtos`: percorre cada produto existente na lista.
-   `p`: variável que representa, a cada repetição, um produto da lista.
-   `p.pre`: acessa o preço daquele produto.

Imagine que a lista tenha três produtos com preços `8500`, `250` e
`450`. A expressão soma esses valores e retorna `9200`.

## 3.3 Sobrecarga do operador `+`: método `__add__`

``` python
def __add__(self, other):
    if isinstance(other, Produto):
        return Carrinho(self.produtos + [other])
    elif isinstance(other, Carrinho):
        return Carrinho(self.produtos + other.produtos)
    else:
        raise TypeError('Você tentou adicionar algo inválido ao carrinho')
```

Esse é um dos pontos centrais do exercício: ele permite usar o operador
`+` com objetos `Carrinho` e `Produto`.

**Linha `def __add__(self, other):`**

-   `__add__`: método especial que o Python procura quando usamos o
    operador `+` com o objeto à esquerda.
-   `self`: é o carrinho que está antes do sinal `+`.
-   `other`: é o objeto que está depois do sinal `+`.

Por exemplo:

``` python
c1 = c1 + p1
```

Nesse caso, `self` representa o carrinho `c1` e `other` representa o
produto `p1`.

**Linha `if isinstance(other, Produto):`**

-   `if`: inicia uma condição.
-   `isinstance(valor, tipo)`: verifica se um objeto pertence a uma
    classe ou tipo.
-   `other`: é o objeto que queremos verificar.
-   `Produto`: é a classe usada na verificação.

Portanto, essa condição pergunta: "O objeto que estou tentando adicionar
é um produto?"

**Linha `return Carrinho(self.produtos + [other])`**

Se `other` for um produto:

-   `self.produtos` é a lista de produtos que já estão no carrinho.
-   `[other]` cria uma lista contendo somente o novo produto.
-   `+` entre listas concatena as listas, criando uma lista com os
    elementos das duas.
-   `Carrinho(...)` cria e devolve um novo objeto `Carrinho`,
    inicializado com a lista resultante.
-   `return` devolve esse novo carrinho.

**Importante:** esse método não altera diretamente a lista do carrinho
original. Ele cria outro carrinho. Por isso, no arquivo principal,
fazemos a reatribuição:

``` python
c1 = c1 + p1
```

O novo carrinho devolvido pelo `__add__` passa a ser associado ao nome
`c1`.

**Linha `elif isinstance(other, Carrinho):`**

-   `elif` significa "senão, se".
-   Essa condição é verificada quando a primeira condição não foi
    verdadeira.
-   Aqui, o programa verifica se o objeto à direita do `+` é outro
    carrinho.

**Linha `return Carrinho(self.produtos + other.produtos)`**

Se `other` for um carrinho:

-   `self.produtos` pega a lista do carrinho da esquerda.
-   `other.produtos` pega a lista do carrinho da direita.
-   O operador `+` concatena as duas listas.
-   `Carrinho(...)` cria um novo carrinho com os produtos reunidos.
-   `return` devolve esse novo carrinho.

É isso que permite fazer:

``` python
c2 = c2 + c1
```

O resultado é um novo carrinho `c2` com os produtos que estavam em `c1`.

**Bloco `else`:**

É executado se `other` não for nem um `Produto` nem um `Carrinho`.

**Linha `raise TypeError(...)`:**

-   `raise`: provoca/lança uma exceção.
-   `TypeError`: tipo de exceção usado quando uma operação recebe um
    tipo de objeto inadequado.
-   A mensagem entre parênteses explica o motivo do erro.

Por exemplo, tentar adicionar um texto ao carrinho, como
`c1 + "caneta"`, provoca esse erro.

## 3.4 Método `__str__` do carrinho

``` python
def __str__(self) -> str:
    linha = "\n" + "-" * 30
    itens = "\n".join(str(p) for p in self.produtos)
    return f'{itens}{linha}\nTotal: {formatar_dinheiro(self.total)}'
```

Esse método define como o carrinho será transformado em texto quando
usamos `str(c1)` ou `print(c1)`.

**Linha `def __str__(self) -> str:`**

Define o método especial de conversão do carrinho para texto. `-> str`
indica que o retorno esperado é uma string.

**Linha `linha = "\n" + "-" * 30`:**

-   `linha`: nome da variável que guardará o separador.
-   `"\n"`: caractere de quebra de linha. Faz o texto seguinte começar
    em outra linha.
-   `"-" * 30`: repete o caractere hífen 30 vezes.
-   `+`: junta as duas strings.

O resultado é uma quebra de linha seguida de 30 hífens.

**Linha `itens = "\n".join(str(p) for p in self.produtos)`:**

Essa linha reúne a representação textual de todos os produtos.

-   `itens`: variável que receberá o texto montado.
-   `"\n".join(...)`: junta vários textos, colocando uma quebra de linha
    entre eles.
-   `str(p)`: transforma cada produto em texto. Isso chama o `__str__`
    da classe `Produto`.
-   `for p in self.produtos`: percorre cada produto que está no
    carrinho.

Assim, cada produto aparece em uma linha separada.

**Linha
`return f'{itens}{linha}\nTotal: {formatar_dinheiro(self.total)}'`:**

Monta e devolve o texto final:

-   `{itens}`: inclui a relação de produtos.
-   `{linha}`: inclui o separador de hífens.
-   `\n`: pula uma linha.
-   `Total:`: texto fixo que identifica o total.
-   `{formatar_dinheiro(self.total)}`: calcula/acessa o total do
    carrinho e formata o valor como moeda.

------------------------------------------------------------------------

# 4. Função `formatar_dinheiro`

``` python
def formatar_dinheiro(valor: float):
    import locale
    locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
    return locale.currency(valor, grouping=True)
```

Essa função recebe um valor numérico e devolve uma representação
monetária conforme a configuração regional escolhida.

**Linha `def formatar_dinheiro(valor: float):`**

-   `def`: define uma função.
-   `formatar_dinheiro`: nome da função.
-   `valor`: parâmetro que receberá o número a formatar.
-   `: float`: indicação de que se espera um número decimal.
-   `:`: inicia o bloco da função.

**Linha `import locale`:**

Importa o módulo `locale`, da biblioteca padrão do Python. Ele oferece
recursos para adaptar a apresentação de números, datas e moedas a
convenções regionais.

A importação está dentro da função. Assim, ela é executada quando a
função é chamada pela primeira vez em cada execução da função. Também
seria possível colocá-la no início do arquivo.

**Linha `locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')`:**

-   `locale.setlocale(...)`: configura a localidade utilizada pelo
    módulo.
-   `locale.LC_ALL`: indica que a configuração será aplicada a todas as
    categorias de localidade.
-   `'pt_BR.UTF-8'`: identifica uma localidade de português do Brasil
    com codificação UTF-8.

Essa configuração permite que a formatação siga convenções brasileiras,
como separador de milhar com ponto e separador decimal com vírgula.

**Linha `return locale.currency(valor, grouping=True)`:**

-   `return`: devolve o resultado.
-   `locale.currency(...)`: formata o número como moeda de acordo com a
    localidade configurada.
-   `valor`: número que será formatado.
-   `grouping=True`: solicita agrupamento dos milhares.

Exemplo esperado em um ambiente com essa localidade instalada:
`R$ 8.500,00`.

**Atenção sobre o sistema:** a localidade `pt_BR.UTF-8` precisa estar
instalada e disponível no sistema operacional. Se o Python informar
`unsupported locale setting`, será necessário instalar/habilitar essa
localidade ou escolher outra solução de formatação. A disponibilidade do
nome da localidade varia conforme o sistema.

------------------------------------------------------------------------

# 5. Arquivo `main.py`

O arquivo principal utiliza as classes criadas em `classes.py`. Ele cria
os objetos, adiciona os produtos aos carrinhos e monta a tabela visual.

## 5.1 Importações do Rich

``` python
from rich.console import Console
from rich.panel import Panel
from rich import print
from rich.table import Table

from classes import *
```

**`from rich.console import Console`**

Importa a classe `Console` do módulo `rich.console`. Ela representa o
terminal de saída e oferece o método `print`, que entende os estilos do
Rich.

**`from rich.panel import Panel`**

Importa `Panel`, usado para colocar um conteúdo dentro de um painel com
borda, título, subtítulo e estilo.

**`from rich import print`**

Importa a versão de `print` fornecida pelo Rich. Ela entende marcações
de estilo como `[bold green]texto[/bold green]`.

No código principal apresentado, essa importação não é necessária,
porque a saída é feita com `console.print(...)`. Poderia ser removida
sem alterar o resultado.

**`from rich.table import Table`**

Importa a classe `Table`, usada para construir tabelas no terminal, com
colunas, linhas, alinhamento e estilos.

**`from classes import *`**

Importa os nomes públicos definidos em `classes.py` para que possam ser
usados diretamente neste arquivo.

No seu projeto, isso permite utilizar `Produto`, `Carrinho` e
`formatar_dinheiro` sem escrever `classes.Produto`, por exemplo.

Para projetos maiores, costuma ser mais claro importar explicitamente:

``` python
from classes import Produto, Carrinho, formatar_dinheiro
```

Assim fica visível exatamente o que o arquivo utiliza.

## 5.2 Definição da função `main`

``` python
def main():
```

-   `def`: define uma função.
-   `main`: nome escolhido para a função principal.
-   `()`: indica que ela não recebe parâmetros.
-   `:`: inicia o bloco de instruções da função.

A função `main` organiza as etapas de execução do programa.

## 5.3 Criando o objeto Console

``` python
console = Console()
```

-   `Console`: classe importada do Rich.
-   `Console()`: cria uma instância dessa classe.
-   `console`: variável que passa a guardar essa instância.

A partir dela, podemos chamar `console.print(...)` para imprimir textos,
tabelas e painéis com os recursos do Rich.

No código original, `console = Console()` aparece duas vezes. A segunda
criação não é necessária: a primeira variável já pode ser reutilizada.

## 5.4 Criando os produtos

``` python
p1 = Produto('Notebook', 8_500)
p2 = Produto('Mause', 250)
p3 = Produto('Fone de Ouvido', 450)
```

Cada linha cria um objeto da classe `Produto`.

**Primeira linha:**

-   `p1`: variável que guardará o primeiro objeto.
-   `=`: operador de atribuição.
-   `Produto(...)`: chama o construtor da classe `Produto`.
-   `'Notebook'`: argumento enviado para `nome`.
-   `8_500`: argumento enviado para `preco`.

O sublinhado em `8_500` é permitido em números Python e serve apenas
para facilitar a leitura. O valor numérico continua sendo 8500.

As outras linhas fazem a mesma coisa:

-   `p2` representa o produto Mause, com preço 250.
-   `p3` representa o produto Fone de Ouvido, com preço 450.

O nome `Mause` foi mantido como aparece no código. Se a intenção era
escrever o nome correto em português, provavelmente seria `Mouse`.

## 5.5 Criando os carrinhos

``` python
c1 = Carrinho()
c2 = Carrinho()
```

Cada linha cria um objeto da classe `Carrinho`.

-   `c1` recebe um carrinho inicialmente vazio.
-   `c2` recebe outro carrinho inicialmente vazio.

Como nenhum argumento foi passado para `Carrinho()`, o parâmetro
`produtos` recebe `None`, e o construtor prepara uma lista vazia.

São dois objetos diferentes, cada um com sua própria lista inicial.

## 5.6 Adicionando produtos com o operador `+`

``` python
c1 = c1 + p1
c1 = c1 + p2
c1 = c1 + p3
```

Essas três linhas usam o método `__add__` da classe `Carrinho`.

**Primeira linha:**

``` python
c1 = c1 + p1
```

1.  O Python encontra o operador `+`.
2.  Como o objeto à esquerda é um `Carrinho`, chama
    `Carrinho.__add__(c1, p1)`.
3.  O método verifica que `p1` é um `Produto`.
4.  Cria um novo carrinho contendo os produtos anteriores de `c1` e o
    produto `p1`.
5.  Devolve esse novo carrinho.
6.  A atribuição guarda o novo objeto no nome `c1`.

**Segunda linha:**

``` python
c1 = c1 + p2
```

O mesmo processo acontece. O novo carrinho contém o Notebook e o Mause.

**Terceira linha:**

``` python
c1 = c1 + p3
```

O processo se repete, agora acrescentando o Fone de Ouvido.

Ao final, `c1.produtos` contém os três produtos.

**Por que escrever `c1 = c1 + p1` em vez de somente `c1 + p1`?**

Porque o método `__add__` devolve um novo carrinho, em vez de modificar
o carrinho anterior. A atribuição é necessária para guardar o objeto
devolvido.

## 5.7 Copiando os produtos de um carrinho para outro

``` python
c2 = c2 + c1
```

Aqui, o objeto à direita do operador `+` é outro `Carrinho`, e não um
`Produto`.

O Python chama o `__add__` de `Carrinho` e a condição
`isinstance(other, Carrinho)` é verdadeira.

O método concatena a lista de `c2` com a lista de `c1`, cria um novo
carrinho e o devolve.

Como `c2` estava vazio, o resultado contém os mesmos três produtos de
`c1`.

**Observação importante:** a concatenação cria uma nova lista, mas não
cria novos objetos `Produto`. As duas listas passam a conter referências
aos mesmos objetos de produto.

------------------------------------------------------------------------

# 6. Montando a tabela com Rich

## 6.1 Criando a tabela

``` python
tabela = Table(
    title="🛒 CARRINHO DE COMPRAS",
    border_style="cyan",
    show_lines=True
)
```

-   `tabela`: variável que guardará a tabela.
-   `Table(...)`: cria uma tabela do Rich.
-   `title="🛒 CARRINHO DE COMPRAS"`: define o título que aparece acima
    da tabela.
-   `border_style="cyan"`: define a cor ciano para as bordas.
-   `show_lines=True`: solicita linhas separadoras entre as linhas da
    tabela.
-   `True`: valor booleano que representa verdadeiro.

A vírgula depois de cada argumento separa os parâmetros enviados à
classe.

## 6.2 Adicionando a primeira coluna

``` python
tabela.add_column("Produto", style="bold white")
```

-   `tabela`: objeto de tabela criado anteriormente.
-   `.`: acessa um método ou atributo do objeto.
-   `add_column(...)`: método que adiciona uma coluna.
-   `"Produto"`: título da coluna.
-   `style="bold white"`: define o texto dessa coluna em branco e
    negrito.

## 6.3 Adicionando a segunda coluna

``` python
tabela.add_column("Preço", justify="right", style="green")
```

-   `add_column`: adiciona outra coluna.
-   `"Preço"`: título da segunda coluna.
-   `justify="right"`: alinha o conteúdo à direita.
-   `style="green"`: apresenta o conteúdo dessa coluna em verde.

A tabela agora tem duas colunas: Produto e Preço.

## 6.4 Percorrendo os produtos do carrinho

``` python
for produto in c1.produtos:
    tabela.add_row(
        produto.nome,
        formatar_dinheiro(produto.pre)
    )
```

**Linha `for produto in c1.produtos:`**

-   `for`: inicia um laço de repetição.
-   `produto`: variável que representa o elemento atual da repetição.
-   `in`: indica de onde os elementos serão retirados.
-   `c1.produtos`: lista de produtos armazenada no carrinho `c1`.
-   `:`: inicia o bloco que será repetido.

O Python percorre a lista um produto de cada vez. Na primeira repetição,
`produto` representa o Notebook; na segunda, o Mause; na terceira, o
Fone de Ouvido.

**Linha `tabela.add_row(`**

Chama o método `add_row`, responsável por adicionar uma linha à tabela.

**Linha `produto.nome,`**

Obtém o nome do produto que está sendo percorrido e o envia para a
primeira coluna.

**Linha `formatar_dinheiro(produto.pre)`**

-   `produto.pre`: acessa o preço do produto atual.
-   `formatar_dinheiro(...)`: transforma esse número em texto monetário.
-   O resultado é enviado para a segunda coluna.

A cada repetição, uma linha é adicionada à tabela. Por isso, não
precisamos escrever manualmente uma linha para cada produto.

## 6.5 Inserindo uma separação antes do total

``` python
tabela.add_section()
```

Chama o método `add_section()` da tabela.

Ele insere uma separação visual entre os produtos e a próxima linha.
Neste programa, a próxima linha será o total.

## 6.6 Adicionando a linha do total

``` python
tabela.add_row(
    "[bold yellow]TOTAL[/bold yellow]",
    f"[bold green]{formatar_dinheiro(c1.total)}[/bold green]"
)
```

**`tabela.add_row(...)`**

Adiciona uma nova linha à tabela.

**Primeiro argumento:**

``` python
"[bold yellow]TOTAL[/bold yellow]"
```

-   `[bold yellow]`: marcação do Rich que inicia um texto amarelo em
    negrito.
-   `TOTAL`: texto que será exibido.
-   `[/bold yellow]`: encerra a marcação de estilo.

**Segundo argumento:**

``` python
f"[bold green]{formatar_dinheiro(c1.total)}[/bold green]"
```

-   `f"..."`: cria uma *f-string*.
-   `[bold green]`: inicia o estilo verde em negrito.
-   `{formatar_dinheiro(c1.total)}`: acessa a propriedade `total` do
    carrinho, formata o resultado como moeda e insere o texto na tabela.
-   `[/bold green]`: encerra o estilo.

O resultado é uma linha com o rótulo TOTAL e o valor calculado pelo
carrinho.

## 6.7 Exibindo a tabela dentro de um painel

``` python
console.print(
    Panel(tabela, border_style="cyan", width=100)
)
```

Vamos por partes:

**`console.print(...)`**

Chama o método `print` do objeto `console`. Ele envia o conteúdo para o
terminal usando a renderização do Rich.

**`Panel(...)`**

Cria um painel em volta do conteúdo informado.

**`tabela`**

É o primeiro argumento do painel. Indica que a tabela será o conteúdo
exibido dentro dele.

**`border_style="cyan"`**

Define a cor ciano para a borda do painel.

**`width=100`**

Solicita uma largura de 100 caracteres para o painel. É importante que o
terminal tenha espaço suficiente para exibi-lo; em terminais estreitos,
uma largura fixa pode causar quebra ou apresentação pouco confortável.

O painel é então passado para `console.print`, que o desenha no
terminal.

------------------------------------------------------------------------

# 7. As outras formas de exibição que aparecem comentadas

No código original há duas alternativas comentadas. Como as linhas
começam com `#`, elas não são executadas. São opções diferentes para
apresentar os carrinhos.

## 7.1 Alternativa com `Panel` e `str(c1)`

``` python
console.print(
    Panel(
        str(c1),
        title="[bold cyan]CARRINHO DE COMPRAS[/bold cyan]",
        subtitle="[bold green]Resumo da compra[/bold green]",
        border_style="cyan",
        expand=False
    )
)
```

-   `console.print(...)`: imprime o conteúdo no terminal.
-   `Panel(...)`: cria um painel.
-   `str(c1)`: transforma o carrinho em texto, chamando o `__str__` da
    classe `Carrinho`.
-   `title=...`: define o título do painel.
-   `subtitle=...`: define o subtítulo.
-   `border_style="cyan"`: define a cor da borda.
-   `expand=False`: evita que o painel se expanda para ocupar toda a
    largura disponível; ele procura ajustar sua largura ao conteúdo.

Essa alternativa utiliza o texto já montado pelo método `__str__` do
carrinho. Ela não cria uma tabela com colunas separadas.

## 7.2 Exibindo o segundo carrinho

``` python
console.print(
    Panel(
        str(c2),
        title="[bold magenta]CARRINHO 2[/bold magenta]",
        border_style="magenta",
        expand=False
    )
)
```

Funciona da mesma maneira, mas utiliza `c2` e define o título e a borda
em magenta.

## 7.3 Alternativa com `print`

``` python
print(c1)
print(c2)
```

Essas instruções exibem os carrinhos no terminal.

Se for utilizado o `print` nativo do Python, ele também transforma os
objetos em texto e chama o método `__str__` correspondente.

Se for utilizado `from rich import print`, o Rich também consegue
interpretar marcações de estilo em strings.

------------------------------------------------------------------------

# 8. Entendendo o bloco final do programa

``` python
if __name__ == "__main__":
    main()
```

Esse bloco controla quando a função principal será executada.

**Linha `if __name__ == "__main__":`**

-   `if`: inicia uma condição.
-   `__name__`: variável especial criada pelo Python em cada módulo.
-   `"__main__"`: valor que `__name__` recebe quando o arquivo é
    executado diretamente.
-   `==`: operador que compara se dois valores são iguais.
-   `:`: inicia o bloco condicionado.

Quando você executa diretamente o arquivo `main.py`, a condição é
verdadeira e a função `main()` é chamada.

Se `main.py` fosse importado por outro arquivo, normalmente `__name__`
teria o nome do módulo, e a função `main()` não seria executada
automaticamente por esse bloco.

**Linha `main()`:**

Chama a função principal. É nesse momento que o programa cria os
produtos, monta os carrinhos e exibe a tabela.

------------------------------------------------------------------------

# 9. Fluxo completo do programa

Veja a sequência lógica:

1.  `main.py` importa as classes e os recursos do Rich.
2.  `main()` é chamada.
3.  O programa cria um objeto `Console`.
4.  São criados três objetos `Produto`.
5.  São criados dois objetos `Carrinho`, inicialmente vazios.
6.  O operador `+` adiciona os três produtos ao carrinho `c1`, por meio
    do método `__add__`.
7.  O operador `+` combina os produtos de `c1` com `c2`.
8.  O programa cria uma tabela Rich.
9.  O `for` percorre `c1.produtos` e adiciona cada produto à tabela.
10. O total é calculado pela propriedade `total`.
11. A tabela é colocada dentro de um painel.
12. `console.print` apresenta o painel no terminal.

## Resultado esperado

O total dos três produtos é:

-   Notebook: R\$ 8.500,00
-   Mause: R\$ 250,00
-   Fone de Ouvido: R\$ 450,00
-   **Total: R\$ 9.200,00**

A apresentação exata pode variar conforme a largura do terminal, a fonte
e a localidade disponível no sistema.

------------------------------------------------------------------------

# 10. Código completo final

Abaixo estão os dois arquivos organizados para trabalhar juntos. Foram
retiradas as importações que não eram utilizadas, removida a criação
duplicada de `Console` e mantida a lógica de adicionar produtos usando
`+`.

## Arquivo `classes.py`

``` python
class Produto:

    def __init__(self, nome: str, preco: float = 0):
        self.nome = nome
        self.pre = preco

    def __str__(self) -> str:
        return f'{self.nome} {formatar_dinheiro(self.pre)}'


class Carrinho:

    def __init__(self, produtos: list = None):
        self.produtos = produtos if produtos is not None else []

    @property
    def total(self):
        return sum(p.pre for p in self.produtos)

    def __add__(self, other):
        if isinstance(other, Produto):
            return Carrinho(self.produtos + [other])

        elif isinstance(other, Carrinho):
            return Carrinho(self.produtos + other.produtos)

        else:
            raise TypeError(
                'Você tentou adicionar algo inválido ao carrinho'
            )

    def __str__(self) -> str:
        linha = "\n" + "-" * 30
        itens = "\n".join(str(p) for p in self.produtos)

        return (
            f'{itens}{linha}\n'
            f'Total: {formatar_dinheiro(self.total)}'
        )


def formatar_dinheiro(valor: float):
    import locale

    locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')

    return locale.currency(valor, grouping=True)
```

## Arquivo `main.py`

``` python
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from classes import Produto, Carrinho, formatar_dinheiro


def main():

    console = Console()

    p1 = Produto('Notebook', 8_500)
    p2 = Produto('Mause', 250)
    p3 = Produto('Fone de Ouvido', 450)

    c1 = Carrinho()
    c2 = Carrinho()

    c1 = c1 + p1
    c1 = c1 + p2
    c1 = c1 + p3

    c2 = c2 + c1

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
        Panel(tabela, border_style="cyan", width=100)
    )


if __name__ == "__main__":
    main()
```

------------------------------------------------------------------------

# 11. Como executar

Deixe os dois arquivos na mesma pasta:

``` text
projeto/
├── classes.py
└── main.py
```

Instale o Rich, caso ainda não esteja instalado:

``` bash
pip install rich
```

Execute o arquivo principal:

``` bash
python main.py
```

**Lembrete:** execute `main.py`, não `classes.py`. O arquivo
`classes.py` contém as definições das classes e da função; o `main.py` é
quem cria os objetos e inicia a apresentação.

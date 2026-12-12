# Curso guiado: entendendo cada linha do carrinho de compras com Python e Rich

Este guia foi refeito para explicar o programa com mais profundidade. O
objetivo não é apenas dizer o que cada comando faz, mas mostrar:

-   o que o Python recebe naquela linha;
-   o que acontece internamente;
-   quais variáveis e objetos são afetados;
-   qual é o resultado depois da execução;
-   por que aquela construção foi escolhida;
-   como ela se conecta às outras partes do programa.

O projeto possui dois arquivos: `classes.py` e `main.py`.

``` text
projeto/
├── classes.py
└── main.py
```

`classes.py` define os objetos e as regras do carrinho. `main.py`
utiliza essas definições para montar os carrinhos e mostrar o resultado
no terminal.

------------------------------------------------------------------------

# PARTE I --- O arquivo `classes.py`

# 1. As importações que estavam no início do seu arquivo

No código original, você tinha:

``` python
from getopt import long_has_args
from logging import setLogRecordFactory
```

Vamos entender a sintaxe antes de analisar cada importação.

## 1.1 O que significa `from ... import ...`?

A palavra `import` permite utilizar recursos que estão em outros
módulos. Um módulo é, de maneira simplificada, um arquivo Python que
contém funções, classes e variáveis.

A estrutura:

``` python
from nome_do_modulo import nome_do_recurso
```

significa:

1.  localize o módulo indicado;
2.  procure nele o recurso indicado;
3.  disponibilize esse recurso para uso neste arquivo.

Na primeira linha:

``` python
from getopt import long_has_args
```

-   `from`: informa de qual módulo virá o recurso.
-   `getopt`: módulo da biblioteca padrão do Python voltado à
    interpretação de argumentos de linha de comando.
-   `import`: solicita a importação.
-   `long_has_args`: nome do recurso importado.

Na segunda:

``` python
from logging import setLogRecordFactory
```

-   `logging`: módulo padrão utilizado para registrar eventos, avisos e
    mensagens de diagnóstico.
-   `setLogRecordFactory`: função que permite configurar como os
    registros de log são criados.

**Essas duas importações não são utilizadas no restante do código
apresentado.** Portanto, não contribuem para criar produtos, adicionar
itens, calcular valores ou exibir a tabela. Podem ser removidas. Manter
importações sem uso deixa o arquivo menos claro e pode confundir quem
está estudando.

Uma importação só é necessária quando o código realmente utiliza o
recurso importado.

------------------------------------------------------------------------

# 2. Entendendo a classe `Produto`

Código:

``` python
class Produto:

    def __init__(self, nome: str, preco: float = 0):
        self.nome = nome
        self.pre = preco

    def __str__(self) -> str:
        # return f'{self.nome} {self.pre} R$ {self.pre * 1.20}'
        return f'{self.nome} {formatar_dinheiro(self.pre)}'
```

Antes de olhar cada linha, entenda a ideia de classe e objeto.

## 2.1 O que é uma classe?

Uma classe é um modelo usado para criar objetos. Imagine uma ficha de
cadastro de produto. A ficha determina que todo produto terá um nome e
um preço. A classe `Produto` é esse modelo.

Quando escrevemos:

``` python
p1 = Produto('Notebook', 8500)
```

não estamos apenas guardando dois valores separados. Estamos criando um
objeto `Produto` que reúne esses valores.

Esse objeto terá atributos próprios:

``` python
p1.nome
p1.pre
```

Se criarmos outro:

``` python
p2 = Produto('Mouse', 250)
```

`p2` será outro objeto, com seus próprios atributos. Alterar o nome de
`p2` não altera automaticamente o nome de `p1`.

## 2.2 Linha `class Produto:`

``` python
class Produto:
```

Vamos separar:

-   `class`: palavra reservada da linguagem Python. Ela inicia a
    definição de uma classe.
-   `Produto`: identificador, ou seja, o nome escolhido para a classe.
-   `:`: dois-pontos indicam que começa um bloco de código pertencente à
    classe.
-   A indentação das linhas seguintes mostra quais instruções pertencem
    à classe.

O nome `Produto` começa com letra maiúscula porque a convenção mais
utilizada em Python para nomes de classes é o padrão
CapWords/PascalCase. Não é uma obrigação sintática, mas facilita
reconhecer que se trata de uma classe.

A classe, por si só, é a definição. Os objetos surgem quando chamamos
essa classe, como em `Produto(...)`.

## 2.3 O construtor `__init__`

``` python
def __init__(self, nome: str, preco: float = 0):
```

O método `__init__` é um método especial. O Python o executa
automaticamente durante a inicialização de um objeto.

Quando fazemos:

``` python
p1 = Produto('Notebook', 8500)
```

o Python cria uma instância de `Produto` e chama seu método `__init__`,
passando os argumentos informados.

Agora vamos examinar cada parte da assinatura.

### `def`

`def` é a palavra reservada usada para definir uma função. Quando a
função está definida dentro de uma classe, normalmente a chamamos de
método.

### `__init__`

É o nome especial reconhecido pelo Python para inicializar os atributos
do objeto.

Os dois sublinhados antes e depois fazem parte do nome. Métodos com esse
padrão são frequentemente chamados de métodos especiais ou *dunder
methods* (double underscore).

Não é necessário chamar `p1.__init__(...)` manualmente no uso normal. A
chamada à classe faz o processo de inicialização.

### `self`

`self` é o parâmetro que representa a instância atual.

Imagine que você crie três objetos:

``` python
p1 = Produto('Notebook', 8500)
p2 = Produto('Mouse', 250)
p3 = Produto('Fone', 450)
```

O mesmo método `__init__` é utilizado nas três criações. Mas, em cada
chamada, `self` representa o objeto que está sendo inicializado naquele
momento.

-   Na criação de `p1`, `self` representa o objeto que será associado a
    `p1`.
-   Na criação de `p2`, `self` representa o objeto que será associado a
    `p2`.
-   Na criação de `p3`, `self` representa o objeto que será associado a
    `p3`.

`self` é uma convenção de nome muito forte em Python. Poderia
tecnicamente ter outro nome, mas não se deve fazer isso: usar `self`
torna o código reconhecível e consistente.

### `nome: str`

-   `nome` é um parâmetro. Parâmetros são nomes que recebem valores
    quando a função é chamada.
-   `: str` é uma anotação de tipo (*type hint*).
-   `str` é o tipo usado para textos, como `"Notebook"`.

A anotação ajuda pessoas, editores e ferramentas de análise a entender o
tipo esperado. Por padrão, ela não converte automaticamente um valor
para string nem impede, sozinha, que alguém passe outro tipo.

### `preco: float = 0`

-   `preco` é outro parâmetro.
-   `: float` indica que se espera um número de ponto flutuante.
-   `= 0` define um valor padrão.

Isso significa que o preço pode ser informado:

``` python
Produto('Caderno', 30)
```

ou omitido:

``` python
Produto('Caderno')
```

No segundo caso, `preco` recebe o valor padrão `0`.

O valor `0` é um inteiro em Python, embora o parâmetro esteja anotado
como `float`. Isso não impede a execução. Se você quiser deixar o padrão
explicitamente decimal, poderia escrever `0.0`.

### Os dois-pontos finais

O `:` ao final da assinatura indica que o corpo do método começa na
linha seguinte. Tudo que estiver indentado dentro dele pertence ao
método.

## 2.4 Linha `self.nome = nome`

``` python
self.nome = nome
```

Essa linha cria ou atualiza um atributo no objeto.

Observe que existem dois usos de `nome`:

-   `self.nome`, à esquerda do `=`, é o atributo que ficará guardado no
    objeto.
-   `nome`, à direita do `=`, é o parâmetro recebido pelo método.

O operador `=` é atribuição: pega o valor da direita e o associa ao
destino da esquerda.

Na criação:

``` python
p1 = Produto('Notebook', 8500)
```

o parâmetro `nome` recebe `"Notebook"`. A linha equivale conceitualmente
a guardar esse texto no atributo do objeto:

``` python
p1.nome  # "Notebook"
```

Não confunda `self.nome` com uma variável global. É um atributo
pertencente à instância.

## 2.5 Linha `self.pre = preco`

``` python
self.pre = preco
```

O funcionamento é igual ao da linha anterior:

-   `self.pre`: atributo do objeto onde o preço ficará guardado.
-   `preco`: parâmetro que recebeu o valor enviado na criação.
-   `=`: atribui o valor do parâmetro ao atributo.

No exemplo:

``` python
p1 = Produto('Notebook', 8500)
```

depois da inicialização:

``` python
p1.nome  # "Notebook"
p1.pre   # 8500
```

O código escolheu chamar o atributo de `pre`, abreviação de preço. É
válido. Uma alternativa mais descritiva seria `self.preco = preco`, mas,
se fizer essa mudança, deverá atualizar todos os usos de `.pre` no
projeto.

------------------------------------------------------------------------

# 3. O método `__str__` da classe `Produto`

Código:

``` python
def __str__(self) -> str:
    # return f'{self.nome} {self.pre} R$ {self.pre * 1.20}'
    return f'{self.nome} {formatar_dinheiro(self.pre)}'
```

## 3.1 Para que serve `__str__`?

Um objeto guarda dados, mas o Python precisa saber como transformá-lo em
texto quando você pede uma representação legível.

O método especial `__str__` define essa representação.

Por exemplo:

``` python
p1 = Produto('Notebook', 8500)
print(p1)
```

Quando `print` recebe um objeto, precisa transformá-lo em texto. Para
isso, solicita sua representação textual, normalmente por meio de
`str(p1)`. Isso faz o Python utilizar o método `__str__` definido na
classe.

Sem um `__str__` próprio, a representação padrão costuma mostrar
informações técnicas do objeto, e não uma descrição amigável do produto.

## 3.2 A assinatura do método

``` python
def __str__(self) -> str:
```

-   `def`: define o método.
-   `__str__`: nome especial utilizado pelo Python para obter texto
    legível do objeto.
-   `self`: representa o produto que está sendo convertido em texto.
-   `-> str`: anotação indicando que o retorno esperado é uma string.
-   `:`: inicia o corpo do método.

O método deve devolver texto. Ele não deve usar `print` como substituto
de `return`: imprimir e retornar são operações diferentes.

## 3.3 A linha comentada

``` python
# return f'{self.nome} {self.pre} R$ {self.pre * 1.20}'
```

O símbolo `#` inicia um comentário. O Python ignora o conteúdo dessa
linha durante a execução.

Se retirássemos o `#`, a linha:

-   pegaria o nome do produto;
-   pegaria seu preço;
-   multiplicaria o preço por `1.20`;
-   montaria uma string com esses valores.

Multiplicar por `1.20` corresponde a acrescentar 20% ao valor original.
Por exemplo, `100 * 1.20` resulta em `120`.

Essa linha está comentada, portanto esse acréscimo não acontece no
programa atual.

## 3.4 A linha ativa com f-string

``` python
return f'{self.nome} {formatar_dinheiro(self.pre)}'
```

Vamos por partes:

### `return`

`return` encerra a execução daquele método e devolve um valor para quem
o chamou.

Se o método for chamado por `str(p1)`, o texto retornado será entregue
ao mecanismo de conversão para string.

### `f'...'`

O `f` antes das aspas indica uma *f-string*, ou string formatada.

Ela permite colocar expressões entre chaves `{}`. O Python avalia essas
expressões e insere seus resultados no texto.

Exemplo simples:

``` python
produto = "Notebook"
texto = f"Produto: {produto}"
```

O resultado será:

``` text
Produto: Notebook
```

### `{self.nome}`

O Python acessa o atributo `nome` do produto atual e coloca seu conteúdo
na string.

### `{formatar_dinheiro(self.pre)}`

Aqui há uma chamada de função dentro da f-string.

1.  `self.pre` acessa o preço do objeto atual.
2.  `formatar_dinheiro(...)` chama a função com esse preço como
    argumento.
3.  A função devolve uma string formatada como moeda.
4.  A f-string insere essa string no texto final.

A função `formatar_dinheiro` aparece mais abaixo no arquivo. Isso
funciona porque o nome da função estará definido quando o método for
efetivamente chamado, desde que o módulo tenha terminado de ser
carregado.

Exemplo esperado, se a localidade estiver disponível:

``` text
Notebook R$ 8.500,00
```

------------------------------------------------------------------------

# 4. Entendendo a classe `Carrinho`

Código original:

``` python
class Carrinho:
    def __init__(self, produtos: list = None):
        self.produtos = produtos if produtos else []

    @property
    def total(self):
        return sum(p.pre for p in self.produtos)

    def __add__(self, other):
        if isinstance(other, Produto):
            return Carrinho(self.produtos + [other])
        elif isinstance(other, Carrinho):
            return Carrinho(self.produtos + other.produtos)
        else:
            raise TypeError('Você tentou adicionar algo inválido ao carrinho')

    def __str__(self) -> str:
        linha = "\n" + "-" * 30
        itens = "\n".join(str(p) for p in self.produtos)
        return f'{itens}{linha}\nTotal: {formatar_dinheiro(self.total)}'
```

A classe `Carrinho` representa uma coleção de produtos. Ela não precisa
conhecer antecipadamente quais produtos serão adicionados. Ela mantém
uma lista e oferece operações para adicionar produtos, juntar carrinhos,
calcular o total e produzir uma descrição textual.

## 4.1 Linha `class Carrinho:`

``` python
class Carrinho:
```

-   `class`: inicia uma definição de classe.
-   `Carrinho`: nome da classe.
-   `:`: inicia o bloco indentado da classe.

A partir dessa definição, podemos criar vários carrinhos independentes:

``` python
c1 = Carrinho()
c2 = Carrinho()
```

Cada instância terá seus próprios atributos.

## 4.2 Construtor do carrinho

``` python
def __init__(self, produtos: list = None):
```

-   `def`: define um método.
-   `__init__`: método executado durante a inicialização do objeto.
-   `self`: representa a instância do carrinho que está sendo criada.
-   `produtos`: parâmetro que pode receber uma lista de produtos.
-   `: list`: anotação indicando que se espera uma lista.
-   `= None`: define `None` como valor padrão quando nenhum argumento é
    passado.
-   `:`: inicia o bloco do método.

Por que aceitar uma lista no construtor? Porque o programa pode criar um
carrinho vazio ou criar um carrinho já com uma lista de produtos.

Exemplos:

``` python
c1 = Carrinho()
```

O parâmetro `produtos` recebe `None`.

Também seria possível:

``` python
c2 = Carrinho([p1, p2])
```

Nesse caso, o parâmetro recebe uma lista que contém referências aos
objetos `p1` e `p2`.

## 4.3 A expressão condicional em uma linha

Código original:

``` python
self.produtos = produtos if produtos else []
```

Essa forma é chamada de expressão condicional. Ela permite escolher
entre dois valores em uma única linha.

A estrutura geral é:

``` python
valor_se_verdadeiro if condição else valor_se_falso
```

Leia a linha assim:

"Coloque em `self.produtos` o valor de `produtos` se `produtos` for
verdadeiro; caso contrário, coloque uma lista vazia."

Detalhes:

-   `self.produtos`: atributo da instância do carrinho.
-   `=`: atribuição.
-   `produtos`: parâmetro recebido pelo construtor.
-   `if produtos`: verifica o valor em um contexto booleano.
-   `else`: define o caminho alternativo.
-   `[]`: cria uma lista vazia.

Em Python, `None` é considerado falso. Uma lista vazia também é
considerada falsa. Por isso, essa expressão usa `[]` tanto quando recebe
`None` quanto quando recebe uma lista vazia.

### Um detalhe importante sobre essa expressão

A intenção é inicializar o carrinho com a lista recebida ou com uma
lista vazia. Uma forma mais precisa é:

``` python
self.produtos = produtos if produtos is not None else []
```

Agora a condição pergunta especificamente se o valor é diferente de
`None`.

A diferença é que uma lista vazia recebida explicitamente continua sendo
a lista recebida. Para este exercício, as duas versões normalmente
produzem o resultado esperado, mas a versão com `is not None` expressa
melhor a intenção.

### Por que não usar `produtos = []` como padrão?

Listas são mutáveis: podem ser alteradas depois de criadas. Usar uma
lista mutável diretamente como valor padrão de um parâmetro pode fazer
várias chamadas compartilharem a mesma lista padrão.

Por isso, é comum usar `None` como padrão e criar uma nova lista dentro
do construtor.

------------------------------------------------------------------------

# 5. O decorador `@property` e o cálculo do total

Código:

``` python
@property
def total(self):
    return sum(p.pre for p in self.produtos)
```

## 5.1 O que é um decorador?

Um decorador é um recurso que modifica ou complementa o comportamento de
uma função ou método.

O símbolo `@` indica o uso de um decorador.

`@property` transforma o método seguinte em uma propriedade. Isso
permite consultar um cálculo como se fosse um atributo.

Sem `@property`, o uso convencional seria:

``` python
c1.total()
```

Com `@property`, o acesso é:

``` python
c1.total
```

Não colocamos parênteses porque estamos acessando a propriedade.

## 5.2 Linha `def total(self):`

``` python
def total(self):
```

-   `def`: define o método.
-   `total`: nome escolhido para a propriedade.
-   `self`: representa o carrinho consultado.
-   `:`: inicia o corpo do método.

Quando escrevemos `c1.total`, o Python executa esse método usando `c1`
como `self`.

## 5.3 A função `sum`

``` python
return sum(p.pre for p in self.produtos)
```

Essa linha contém uma função nativa e uma expressão geradora.

### `self.produtos`

Acessa a lista que pertence ao carrinho atual.

Imagine que ela contenha:

``` python
[p1, p2, p3]
```

Cada elemento é uma referência a um objeto `Produto`.

### `for p in self.produtos`

Percorre os elementos da lista.

-   `for`: inicia a repetição.
-   `p`: variável temporária que representa o elemento atual.
-   `in`: indica a coleção percorrida.
-   `self.produtos`: lista percorrida.

Em cada passagem, `p` aponta para um dos produtos.

### `p.pre`

Acessa o atributo `pre` do produto atual.

### `p.pre for p in self.produtos`

Essa parte produz os preços um a um. É uma expressão geradora: ela
fornece os valores para a função `sum` sem exigir que você escreva um
laço tradicional separado.

### `sum(...)`

A função nativa `sum` soma os números recebidos.

Se os preços forem:

``` text
8500
250
450
```

a soma será:

``` text
9200
```

### `return`

Devolve o resultado da soma.

**Importante:** a propriedade não guarda um total fixo. Ela calcula a
soma quando é consultada. Se a lista de produtos mudar, a próxima
consulta a `c1.total` refletirá os itens presentes naquele momento.

------------------------------------------------------------------------

# 6. Sobrecarga do operador `+`: o coração do exercício

Código:

``` python
def __add__(self, other):
    if isinstance(other, Produto):
        return Carrinho(self.produtos + [other])
    elif isinstance(other, Carrinho):
        return Carrinho(self.produtos + other.produtos)
    else:
        raise TypeError('Você tentou adicionar algo inválido ao carrinho')
```

Este método permite que o operador `+` tenha um comportamento definido
para objetos da classe `Carrinho`.

Em vez de usar uma chamada explícita como:

``` python
c1.adicionar(p1)
```

o exercício permite escrever:

``` python
c1 = c1 + p1
```

O sinal `+` normalmente é utilizado com números e strings, mas em Python
classes podem definir como ele deve funcionar para seus próprios
objetos.

## 6.1 Assinatura `def __add__(self, other):`

-   `def`: define o método.
-   `__add__`: método especial associado à operação de adição.
-   `self`: objeto que está à esquerda do operador.
-   `other`: objeto que está à direita do operador.
-   `:`: inicia o bloco.

Ao executar:

``` python
c1 + p1
```

o Python tenta executar, conceitualmente:

``` python
c1.__add__(p1)
```

Portanto, dentro do método:

-   `self` representa `c1`;
-   `other` representa `p1`.

Ao executar:

``` python
c2 + c1
```

-   `self` representa `c2`;
-   `other` representa `c1`.

## 6.2 Primeira condição: verificar se é um Produto

``` python
if isinstance(other, Produto):
```

Vamos analisar:

-   `if`: inicia uma decisão condicional.
-   `isinstance`: função nativa que verifica se um objeto é uma
    instância de determinada classe ou de uma subclasse dela.
-   `other`: objeto que será testado.
-   `Produto`: classe com a qual queremos comparar o tipo do objeto.
-   `:`: inicia o bloco que será executado se o resultado for
    verdadeiro.

A pergunta feita pelo Python é:

"`other` é um objeto da classe `Produto`?"

No caso de:

``` python
c1 + p1
```

a resposta é verdadeira, pois `p1` foi criado com `Produto(...)`.

## 6.3 Adicionando um produto à lista

``` python
return Carrinho(self.produtos + [other])
```

Essa linha merece atenção porque reúne várias operações.

### Parte 1: `self.produtos`

Acessa a lista de produtos do carrinho que está à esquerda do `+`.

### Parte 2: `[other]`

Os colchetes criam uma lista.

Como `other` é um produto, `[other]` é uma lista com um único elemento:
o produto que queremos acrescentar.

Se `other` for `p1`, então:

``` python
[other]
```

representa uma lista contendo `p1`.

### Parte 3: `self.produtos + [other]`

Quando o operador `+` é usado com listas, ele concatena as listas, isto
é, produz uma nova lista com os elementos da primeira seguidos dos
elementos da segunda.

Exemplo:

``` python
lista_a = ['Notebook', 'Mouse']
lista_b = ['Fone']

resultado = lista_a + lista_b
```

Resultado:

``` python
['Notebook', 'Mouse', 'Fone']
```

No carrinho, a operação é equivalente: a lista atual é combinada com uma
lista que contém o novo produto.

### Parte 4: `Carrinho(...)`

O resultado da concatenação é passado para o construtor da classe
`Carrinho`.

Isso cria um novo objeto carrinho, inicializado com a lista resultante.

### Parte 5: `return`

O novo carrinho é devolvido a quem executou a operação.

### Atenção: o carrinho anterior não é alterado por esse método

O método `__add__` apresentado cria uma nova lista e um novo carrinho.
Ele não usa `append` para alterar a lista original.

Por isso, esta linha do `main.py` é necessária:

``` python
c1 = c1 + p1
```

A parte à direita cria e devolve um novo carrinho. O `=` associa esse
novo objeto ao nome `c1`.

Se você escrevesse apenas:

``` python
c1 + p1
```

o método seria executado e devolveria um novo carrinho, mas o resultado
não seria guardado em `c1`. O nome `c1` continuaria apontando para o
carrinho anterior.

## 6.4 Segunda condição: verificar se é outro Carrinho

``` python
elif isinstance(other, Carrinho):
```

-   `elif`: abreviação de "else if", ou "senão, se".
-   Essa condição é testada se a condição anterior não foi verdadeira.
-   `isinstance(other, Carrinho)`: verifica se `other` é um objeto da
    classe `Carrinho`.

Essa condição permite juntar dois carrinhos:

``` python
c2 = c2 + c1
```

Como `c1` é um carrinho, o primeiro teste (`Produto`) é falso e o
segundo teste (`Carrinho`) é verdadeiro.

## 6.5 Concatenando as listas dos dois carrinhos

``` python
return Carrinho(self.produtos + other.produtos)
```

Agora existem duas listas:

-   `self.produtos`: lista do carrinho à esquerda;
-   `other.produtos`: lista do carrinho à direita.

O `+` concatena as duas listas.

Depois, `Carrinho(...)` cria um novo carrinho com o resultado, e
`return` devolve esse objeto.

No exemplo do programa:

``` python
c2 = c2 + c1
```

`c2` começa vazio. `c1` contém três produtos. A concatenação de uma
lista vazia com a lista de `c1` resulta em uma lista com os três
produtos.

## 6.6 O bloco `else`

``` python
else:
    raise TypeError('Você tentou adicionar algo inválido ao carrinho')
```

`else` é executado quando nenhuma das condições anteriores foi
verdadeira.

Isso significa que o objeto recebido não foi reconhecido como `Produto`
nem como `Carrinho`.

### `raise`

`raise` lança uma exceção. Uma exceção sinaliza que ocorreu uma situação
que impede a operação normal.

### `TypeError`

É uma classe de exceção usada quando uma operação recebe um tipo de
valor inadequado.

### Mensagem

``` python
'Você tentou adicionar algo inválido ao carrinho'
```

É a mensagem que acompanha a exceção e ajuda a entender o problema.

Por exemplo:

``` python
c1 = Carrinho()
c1 = c1 + "caneta"
```

A string `"caneta"` não é um `Produto` nem um `Carrinho`. O método chega
ao `else` e lança `TypeError`.

Esse tratamento evita que o carrinho aceite silenciosamente objetos que
não fazem parte do modelo esperado.

------------------------------------------------------------------------

# 7. O método `__str__` da classe `Carrinho`

Código:

``` python
def __str__(self) -> str:
    linha = "\n" + "-" * 30
    itens = "\n".join(str(p) for p in self.produtos)
    return f'{itens}{linha}\nTotal: {formatar_dinheiro(self.total)}'
```

Esse método define como o carrinho inteiro será representado como texto.

## 7.1 Assinatura

``` python
def __str__(self) -> str:
```

-   `def`: define o método.
-   `__str__`: método especial de conversão para texto.
-   `self`: representa o carrinho atual.
-   `-> str`: indica que o retorno esperado é uma string.
-   `:`: inicia o bloco.

Quando executamos `str(c1)`, o Python chama esse método.

## 7.2 Criando a linha separadora

``` python
linha = "\n" + "-" * 30
```

Essa linha faz duas operações.

### `"\n"`

É o caractere de nova linha. Ele faz o conteúdo seguinte aparecer na
linha de baixo.

### `"-" * 30`

O operador `*`, quando usado com uma string e um inteiro, repete o
texto.

``` python
"-" * 5
```

produz:

``` text
-----
```

Portanto, `"-" * 30` produz 30 hífens.

### O `+`

O operador `+` concatena as duas strings: uma quebra de linha seguida
dos hífens.

### A atribuição

O resultado é guardado na variável local `linha`.

Variável local é aquela criada dentro de uma função ou método e
utilizada naquele escopo.

## 7.3 Transformando os produtos em texto e juntando-os

``` python
itens = "\n".join(str(p) for p in self.produtos)
```

Essa é uma linha importante. Vamos desmontá-la.

### `self.produtos`

É a lista de produtos do carrinho atual.

### `for p in self.produtos`

Percorre a lista. Em cada repetição, `p` representa um produto.

### `str(p)`

Transforma o produto atual em texto.

Como `p` é um objeto da classe `Produto`, o Python utiliza o `__str__`
de `Produto`. É esse método que produz textos como:

``` text
Notebook R$ 8.500,00
```

### `str(p) for p in self.produtos`

Essa construção gera a representação textual de cada produto. É uma
expressão geradora.

### `"\n".join(...)`

`join` é um método de strings que reúne vários textos em uma única
string.

O texto que aparece antes de `.join` é o separador. Aqui o separador é
`"\n"`, portanto cada produto fica em uma linha.

Exemplo:

``` python
nomes = ["Notebook", "Mouse", "Fone"]
texto = "\n".join(nomes)
```

Resultado:

``` text
Notebook
Mouse
Fone
```

### Atribuição em `itens`

O texto completo é guardado na variável local `itens`.

## 7.4 Montando o texto final

``` python
return f'{itens}{linha}\nTotal: {formatar_dinheiro(self.total)}'
```

Essa f-string reúne os elementos do carrinho.

-   `return`: devolve o texto final.
-   `f'...'`: permite inserir valores entre chaves.
-   `{itens}`: insere a lista de produtos já convertida em texto.
-   `{linha}`: insere a quebra de linha e os hífens.
-   `\n`: acrescenta outra quebra de linha.
-   `Total:`: texto fixo que identifica o valor final.
-   `{formatar_dinheiro(self.total)}`: consulta a propriedade `total`,
    formata o resultado como moeda e insere o texto.

Observe a relação entre métodos:

1.  `Carrinho.__str__` percorre os produtos.
2.  Para cada produto, chama `str(p)`.
3.  `Produto.__str__` formata o nome e o preço.
4.  `Carrinho.__str__` junta todos os textos.
5.  A propriedade `total` calcula a soma.
6.  `formatar_dinheiro` transforma a soma em moeda.
7.  O método devolve a descrição completa do carrinho.

Isso é um exemplo de objetos colaborando: o carrinho utiliza o
comportamento de cada produto para montar sua própria representação.

------------------------------------------------------------------------

# 8. A função `formatar_dinheiro`

Código original:

``` python
def formatar_dinheiro(valor: float):

    import locale
    locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
    return locale.currency(valor, grouping=True)
```

A função recebe um número e devolve sua representação como moeda.

## 8.1 Definição da função

``` python
def formatar_dinheiro(valor: float):
```

-   `def`: inicia uma definição de função.
-   `formatar_dinheiro`: nome da função.
-   `(` e `)`: delimitam os parâmetros.
-   `valor`: parâmetro que recebe o número que será formatado.
-   `: float`: anotação que indica a expectativa de um número decimal.
-   `:`: inicia o corpo da função.

Uma função evita repetir a mesma lógica em vários pontos do programa.
Tanto `Produto` quanto `Carrinho` podem chamar essa função.

## 8.2 Importando `locale`

``` python
import locale
```

-   `import`: importa um módulo.
-   `locale`: módulo da biblioteca padrão que permite utilizar
    convenções regionais.

Essas convenções incluem regras de apresentação de números, datas e
moedas.

A importação está dentro da função. É permitido importar dentro de
funções, embora também seja comum colocar importações no início do
arquivo.

## 8.3 Configurando a localidade

``` python
locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
```

Vamos dividir os elementos:

-   `locale`: módulo importado.
-   `.`: acessa um recurso do módulo.
-   `setlocale`: função que configura a localidade.
-   `locale.LC_ALL`: constante que indica a aplicação da configuração a
    todas as categorias de localidade.
-   `'pt_BR.UTF-8'`: nome da localidade solicitada.

A intenção é usar as convenções do português do Brasil, como:

``` text
R$ 8.500,00
```

A configuração depende do sistema operacional. O nome `pt_BR.UTF-8` pode
existir em um Linux com a localidade instalada, mas não necessariamente
em todos os ambientes Windows ou em todas as distribuições.

Se a localidade não estiver disponível, o Python pode lançar:

``` text
locale.Error: unsupported locale setting
```

Outro ponto: `setlocale` altera a configuração de localidade do
processo. Não é uma configuração isolada apenas para aquela chamada de
formatação. Por isso, em programas maiores, é bom evitar alterar a
localidade repetidamente.

## 8.4 Formatando o número como moeda

``` python
return locale.currency(valor, grouping=True)
```

-   `return`: devolve o resultado da função.
-   `locale.currency(...)`: função que formata um número como valor
    monetário usando a localidade atual.
-   `valor`: número recebido como argumento.
-   `grouping=True`: solicita agrupamento de milhares.

Exemplo esperado, se a localidade estiver configurada:

``` python
formatar_dinheiro(8500)
```

Resultado:

``` text
R$ 8.500,00
```

A função retorna uma string. Ela não altera o valor numérico original.

------------------------------------------------------------------------

# PARTE II --- O arquivo `main.py`

O arquivo `main.py` utiliza as classes. É nele que o programa começa a
executar o fluxo do exercício.

# 9. Importações do arquivo principal

Código original:

``` python
from rich.console import Console
from rich.panel import Panel
from rich import print
from rich.table import Table

from classes import *
```

## 9.1 `from rich.console import Console`

-   `rich`: biblioteca externa instalada com `pip`.
-   `console`: módulo dentro da biblioteca Rich.
-   `Console`: classe importada desse módulo.

A classe `Console` oferece uma forma de escrever no terminal com cores,
estilos e componentes visuais do Rich.

## 9.2 `from rich.panel import Panel`

Importa a classe `Panel`.

Ela cria uma moldura em volta de um conteúdo. Pode receber um título,
subtítulo, estilo de borda e outras configurações.

## 9.3 `from rich import print`

Importa a função `print` do Rich.

Ela funciona de maneira parecida com o `print` nativo, mas reconhece
marcações de estilo do Rich, como:

``` python
print("[bold green]Sucesso![/bold green]")
```

No seu código com `console.print(...)`, essa importação não é usada.
Portanto, pode ser removida.

É importante perceber que `print` e `console.print` não são exatamente a
mesma chamada:

-   `print(...)` chama a função importada.
-   `console.print(...)` chama o método do objeto `console`.

## 9.4 `from rich.table import Table`

Importa a classe `Table`, que permite construir tabelas no terminal.

Com ela, podemos definir colunas, adicionar linhas, controlar
alinhamento e aplicar estilos.

## 9.5 `from classes import *`

Essa linha importa os nomes públicos disponíveis no módulo `classes`.

No seu projeto, isso permite acessar diretamente:

``` python
Produto
Carrinho
formatar_dinheiro
```

O `*` significa importar os nomes públicos, em vez de listar cada um.

É mais didático e explícito usar:

``` python
from classes import Produto, Carrinho, formatar_dinheiro
```

Assim, qualquer pessoa que leia o `main.py` consegue identificar
exatamente quais recursos vieram de `classes.py`.

------------------------------------------------------------------------

# 10. A função principal `main()`

Código:

``` python
def main():
```

-   `def`: define uma função.
-   `main`: nome da função.
-   `()`: indica que ela não recebe parâmetros.
-   `:`: inicia o bloco da função.

A função `main` é utilizada para organizar as instruções que fazem o
programa funcionar. Em vez de deixar todas as instruções soltas no
arquivo, agrupamos o fluxo principal em uma função.

Definir a função não significa executá-la imediatamente. A execução
acontece quando ela é chamada, mais adiante, no bloco
`if __name__ == "__main__":`.

# 11. Criando o objeto `Console`

``` python
console = Console()
```

-   `Console`: classe importada do Rich.
-   `()`: chama a classe para criar uma instância.
-   `=`: associa a instância criada ao nome `console`.

Depois disso, `console` é um objeto que oferece métodos de saída, entre
eles `print`.

Por exemplo:

``` python
console.print("Olá")
```

No seu código, o objeto será usado para apresentar o painel que contém a
tabela.

No código original, essa criação aparecia duas vezes. A segunda criação
não era necessária. Uma instância pode ser reutilizada durante toda a
função.

# 12. Criando os três produtos

Código:

``` python
p1 = Produto('Notebook', 8_500)
p2 = Produto('Mause', 250)
p3 = Produto('Fone de Ouvido', 450)
```

Essas linhas criam três instâncias da classe `Produto`.

## 12.1 Primeira linha

``` python
p1 = Produto('Notebook', 8_500)
```

Passo a passo:

1.  O Python encontra `Produto(...)`.
2.  Localiza a classe `Produto`, importada de `classes.py`.
3.  Cria uma nova instância.
4.  Executa o método `__init__` dessa classe.
5.  Passa `'Notebook'` para o parâmetro `nome`.
6.  Passa `8_500` para o parâmetro `preco`.
7.  O construtor guarda esses valores nos atributos `self.nome` e
    `self.pre`.
8.  A instância criada é associada ao nome `p1`.

O sublinhado em `8_500` é permitido em literais numéricos do Python. Ele
é apenas um separador visual. O valor é 8500, não uma string.

Depois da criação:

``` python
p1.nome  # "Notebook"
p1.pre   # 8500
```

## 12.2 Segunda linha

``` python
p2 = Produto('Mause', 250)
```

Repete o processo:

-   cria outra instância;
-   `nome` recebe `"Mause"`;
-   `preco` recebe `250`;
-   o objeto criado fica associado ao nome `p2`.

O texto `Mause` foi mantido como estava no código enviado. Se você quis
dizer o periférico de computador, a grafia usual é `Mouse`.

## 12.3 Terceira linha

``` python
p3 = Produto('Fone de Ouvido', 450)
```

Cria uma terceira instância:

-   nome: `"Fone de Ouvido"`;
-   preço: `450`;
-   referência ao objeto: `p3`.

Ao terminar essas três linhas, existem três objetos `Produto` distintos.

# 13. Criando os dois carrinhos

``` python
c1 = Carrinho()
c2 = Carrinho()
```

## 13.1 `c1 = Carrinho()`

1.  O Python localiza a classe `Carrinho`.
2.  Cria uma nova instância.
3.  Executa `Carrinho.__init__`.
4.  Como nenhum argumento foi informado, `produtos` recebe `None`.
5.  O construtor cria uma lista vazia e a associa ao atributo
    `self.produtos`.
6.  A instância é associada ao nome `c1`.

Depois da linha:

``` python
c1.produtos
```

o resultado é:

``` python
[]
```

## 13.2 `c2 = Carrinho()`

O mesmo processo cria outro carrinho, independente do primeiro.

`c2.produtos` também começa como lista vazia.

São dois objetos diferentes. A lista de `c1` não é a mesma lista de
`c2`.

# 14. A linha comentada com `append`

No código original havia:

``` python
# #c1.produtos.append(p1)
```

Ela começa com `#`, portanto não é executada.

Se fosse escrita sem comentário:

``` python
c1.produtos.append(p1)
```

aconteceria o seguinte:

-   `c1`: acessa o carrinho.
-   `.produtos`: acessa a lista interna do carrinho.
-   `.append(...)`: chama o método de lista que acrescenta um elemento
    ao final.
-   `p1`: objeto que será acrescentado.

Diferentemente do seu `__add__`, `append` altera a lista existente. Ele
não cria um novo carrinho.

O exercício está utilizando a sobrecarga do operador `+` para praticar
métodos especiais. Por isso, as linhas ativas usam `c1 = c1 + p1`, e não
`append`.

# 15. Adicionando os produtos ao primeiro carrinho

Código:

``` python
c1 = c1 + p1
c1 = c1 + p2
c1 = c1 + p3
```

Essas três linhas são o ponto em que os produtos realmente entram no
carrinho.

## 15.1 Primeira adição

``` python
c1 = c1 + p1
```

Antes da linha:

-   `c1.produtos` é uma lista vazia;
-   `p1` é o objeto Produto Notebook.

O Python avalia primeiro a expressão à direita do `=`:

``` python
c1 + p1
```

Como `c1` é um objeto `Carrinho`, o Python utiliza o método `__add__`
dessa classe.

A chamada pode ser entendida como:

``` python
c1.__add__(p1)
```

Dentro do método:

-   `self` é o carrinho atual;
-   `other` é `p1`;
-   `isinstance(other, Produto)` resulta em `True`;
-   o método concatena a lista atual com `[p1]`;
-   cria um novo `Carrinho` com essa lista;
-   devolve o novo objeto.

Depois, o `=` associa o objeto devolvido ao nome `c1`.

Agora a lista de `c1` contém o Notebook.

## 15.2 Segunda adição

``` python
c1 = c1 + p2
```

Agora `c1` já contém o Notebook.

O Python chama novamente `__add__`, dessa vez com `p2` como `other`.

O método cria uma lista com os produtos anteriores mais o Mause. Devolve
um novo carrinho, e a atribuição atualiza o nome `c1`.

Agora `c1.produtos` contém:

``` text
Notebook
Mause
```

## 15.3 Terceira adição

``` python
c1 = c1 + p3
```

O processo se repete com o objeto `p3`.

Ao final, a lista de `c1` contém três referências:

``` text
p1
p2
p3
```

Ou seja, os três produtos estão no primeiro carrinho.

## 15.4 Visualizando a evolução da lista

  Momento                  Conteúdo de `c1.produtos`
  ------------------------ ---------------------------
  Após `c1 = Carrinho()`   `[]`
  Após `c1 = c1 + p1`      `[p1]`
  Após `c1 = c1 + p2`      `[p1, p2]`
  Após `c1 = c1 + p3`      `[p1, p2, p3]`

Essa tabela mostra por que as três atribuições são importantes.

# 16. Adicionando um carrinho a outro

``` python
c2 = c2 + c1
```

Neste ponto:

-   `c2` é um carrinho vazio;
-   `c1` é um carrinho com três produtos.

O Python avalia `c2 + c1`.

Como o objeto à direita é da classe `Carrinho`, o método `__add__`
executa a segunda condição:

``` python
elif isinstance(other, Carrinho):
```

Depois, executa:

``` python
return Carrinho(self.produtos + other.produtos)
```

Substituindo os nomes pelos objetos envolvidos:

-   `self.produtos` corresponde à lista de `c2`;
-   `other.produtos` corresponde à lista de `c1`.

A lista de `c2` está vazia. A lista de `c1` tem os três produtos. A
concatenação produz uma nova lista com os três elementos.

O método cria um novo carrinho com essa lista e o devolve. A atribuição
guarda esse novo objeto no nome `c2`.

**Um detalhe importante:** a lista é nova, mas os objetos `Produto` não
são clonados. As duas listas podem conter referências aos mesmos objetos
de produto. Isso é chamado de cópia superficial (*shallow copy*) da
coleção.

Para o exercício, isso significa que os dois carrinhos têm os três
produtos, mas não são o mesmo objeto carrinho.

# 17. Criando a tabela do Rich

Código:

``` python
tabela = Table(
    title="🛒 CARRINHO DE COMPRAS",
    border_style="cyan",
    show_lines=True
)
```

Antes de adicionar produtos, o programa cria a estrutura da tabela.

## 17.1 `tabela = Table(...)`

-   `tabela`: nome da variável que guardará a tabela.
-   `=`: atribuição.
-   `Table`: classe importada de `rich.table`.
-   `(...)`: chamada ao construtor da classe, com os argumentos de
    configuração.

A tabela é um objeto. Depois de criada, podemos chamar métodos desse
objeto, como `add_column`, `add_row` e `add_section`.

## 17.2 Argumento `title`

``` python
title="🛒 CARRINHO DE COMPRAS",
```

Define o título que o Rich apresentará na parte superior da tabela.

-   `title`: nome do parâmetro.
-   `=`: associa o valor ao parâmetro.
-   `"🛒 CARRINHO DE COMPRAS"`: string que será exibida.
-   A vírgula separa esse argumento do próximo.

O emoji é apenas um caractere visual incluído no texto.

## 17.3 Argumento `border_style`

``` python
border_style="cyan",
```

Define o estilo/cor das bordas da tabela.

-   `border_style`: parâmetro de configuração da tabela.
-   `"cyan"`: nome de uma cor reconhecida pelo Rich.

A cor não altera os dados. Ela altera apenas a apresentação.

## 17.4 Argumento `show_lines`

``` python
show_lines=True
```

Define se o Rich deve mostrar linhas horizontais entre as linhas da
tabela.

-   `show_lines`: parâmetro de configuração.
-   `True`: valor booleano verdadeiro.

Em Python, os valores booleanos são `True` e `False`, com inicial
maiúscula.

# 18. Adicionando as colunas

## 18.1 Primeira coluna

``` python
tabela.add_column("Produto", style="bold white")
```

-   `tabela`: objeto que representa a tabela.
-   `.`: operador de acesso a um método ou atributo.
-   `add_column`: método que adiciona uma coluna.
-   `"Produto"`: texto que será usado como cabeçalho da coluna.
-   `style`: parâmetro que configura o estilo do conteúdo dessa coluna.
-   `"bold white"`: estilo em branco e negrito.

O método é chamado no objeto `tabela`. Não é uma função solta: é um
comportamento disponibilizado pela classe `Table`.

## 18.2 Segunda coluna

``` python
tabela.add_column("Preço", justify="right", style="green")
```

Essa chamada cria a segunda coluna.

-   `"Preço"`: cabeçalho da coluna.
-   `justify="right"`: alinha o conteúdo à direita.
-   `style="green"`: utiliza verde para o conteúdo.

Alinhar preços à direita é útil porque facilita comparar visualmente os
valores.

Ao final dessas duas chamadas, a tabela tem duas colunas:

``` text
Produto | Preço
```

Ainda não há produtos nas linhas. Foram criados apenas os cabeçalhos.

# 19. O laço `for` que percorre os produtos

Código:

``` python
for produto in c1.produtos:
    tabela.add_row(
        produto.nome,
        formatar_dinheiro(produto.pre)
    )
```

Essa parte é responsável por preencher a tabela com os produtos que já
estão dentro de `c1`.

## 19.1 A linha do `for`

``` python
for produto in c1.produtos:
```

-   `for`: inicia um laço de repetição.
-   `produto`: variável que receberá um elemento da lista em cada
    repetição.
-   `in`: indica a coleção que será percorrida.
-   `c1.produtos`: lista de produtos do primeiro carrinho.
-   `:`: inicia o bloco que será executado em cada repetição.

O Python percorre a lista em ordem.

Como existem três produtos, o bloco será executado três vezes.

Na primeira repetição:

``` python
produto
```

representa o objeto `p1`.

Na segunda, representa `p2`.

Na terceira, representa `p3`.

O nome `produto` é uma variável temporária do laço. Poderia ter outro
nome, como `p`, mas usar `produto` torna a leitura mais clara.

## 19.2 A chamada `tabela.add_row`

``` python
tabela.add_row(
```

-   `tabela`: objeto que representa a tabela.
-   `.`: acesso ao método.
-   `add_row`: método que acrescenta uma linha.
-   `(`: começa a lista de argumentos enviados ao método.

Como a tabela possui duas colunas, cada linha deve fornecer dois
valores, um para cada coluna.

## 19.3 Primeiro valor da linha

``` python
produto.nome,
```

Acessa o atributo `nome` do produto que está sendo tratado na repetição
atual.

Na primeira repetição, o valor é `"Notebook"`.

Na segunda, `"Mause"`.

Na terceira, `"Fone de Ouvido"`.

Esse argumento ocupa a primeira coluna, cujo cabeçalho é `Produto`.

## 19.4 Segundo valor da linha

``` python
formatar_dinheiro(produto.pre)
```

A expressão faz duas coisas:

1.  `produto.pre` acessa o preço do objeto atual.
2.  `formatar_dinheiro(...)` recebe esse preço e devolve uma string
    monetária.

O resultado é enviado à segunda coluna, cujo cabeçalho é `Preço`.

## 19.5 Fechando a chamada

``` python
)
```

Fecha a chamada do método `add_row`.

A indentação mostra que `tabela.add_row(...)` pertence ao bloco do
`for`. Portanto, a linha será executada uma vez para cada produto.

## 19.6 Por que usar `for` em vez de escrever três linhas manualmente?

Seria possível escrever:

``` python
tabela.add_row(p1.nome, formatar_dinheiro(p1.pre))
tabela.add_row(p2.nome, formatar_dinheiro(p2.pre))
tabela.add_row(p3.nome, formatar_dinheiro(p3.pre))
```

Mas essa abordagem exige conhecer antecipadamente quantos produtos
existem e repetir o código.

Com `for`, a tabela acompanha a quantidade de itens que estiver na
lista. Se amanhã o carrinho tiver dez produtos, o laço percorrerá os dez
sem precisar criar novas chamadas manualmente.

# 20. Separando a área do total

``` python
tabela.add_section()
```

-   `tabela`: objeto da tabela.
-   `.`: acesso ao método.
-   `add_section`: método que adiciona uma separação/seção visual.
-   `()`: chamada do método sem argumentos.

No seu exemplo, essa chamada cria uma divisão visual antes da linha do
total.

Ela não calcula nada e não altera os produtos. Seu papel é
exclusivamente visual.

# 21. Adicionando a linha TOTAL

Código:

``` python
tabela.add_row(
    "[bold yellow]TOTAL[/bold yellow]",
    f"[bold green]{formatar_dinheiro(c1.total)}[/bold green]"
)
```

Essa chamada adiciona mais uma linha, agora com o rótulo e o valor
total.

## 21.1 Primeiro argumento

``` python
"[bold yellow]TOTAL[/bold yellow]",
```

Essa é uma string com marcações de estilo do Rich.

-   `[bold yellow]`: inicia um trecho em negrito e amarelo.
-   `TOTAL`: texto que será exibido.
-   `[/bold yellow]`: encerra a aplicação desse estilo.

Essas marcações são interpretadas pelo Rich durante a renderização. Não
são comandos da linguagem Python nem fazem parte do cálculo.

## 21.2 Segundo argumento

``` python
f"[bold green]{formatar_dinheiro(c1.total)}[/bold green]"
```

Vamos separar:

-   `f"..."`: f-string, que permite inserir o resultado de uma expressão
    entre chaves.
-   `[bold green]`: inicia o estilo verde em negrito.
-   `{...}`: região da f-string que o Python avalia.
-   `formatar_dinheiro(c1.total)`: calcula/acessa o total e formata o
    valor.
-   `[/bold green]`: encerra o estilo.

## 21.3 O que acontece em `c1.total`?

`total` é uma propriedade da classe `Carrinho`.

Por causa de `@property`, o acesso:

``` python
c1.total
```

executa o método `total` e devolve a soma dos preços.

Não é necessário escrever `c1.total()`.

## 21.4 Por que o total é calculado novamente?

O laço anterior apenas adicionou os nomes e preços individuais à tabela.
A linha do total precisa obter a soma dos preços.

Por isso, consulta a propriedade `c1.total`, que percorre a lista e soma
os atributos `pre`.

Depois, `formatar_dinheiro` converte o número em texto monetário.

# 22. Exibindo a tabela dentro do painel

Código:

``` python
console.print(
    Panel(tabela, border_style="cyan", width=100)
)
```

Essa construção possui uma chamada dentro de outra chamada.

## 22.1 `Panel(...)`

Primeiro, o Python precisa criar o painel.

-   `Panel`: classe importada de `rich.panel`.
-   `tabela`: conteúdo que será colocado dentro do painel.
-   `border_style="cyan"`: configura a cor da borda.
-   `width=100`: solicita largura de 100 caracteres para o painel.

O painel não calcula o total nem percorre os produtos. Ele recebe um
conteúdo já construído: a tabela.

## 22.2 `console.print(...)`

Depois que o painel é construído, ele é passado ao método `print` do
objeto `console`.

-   `console`: instância de `Console`.
-   `.`: acesso ao método.
-   `print`: método que renderiza o conteúdo no terminal.
-   `Panel(...)`: objeto painel que será exibido.

A ordem conceitual é:

1.  criar a tabela;
2.  preencher a tabela;
3.  criar um painel contendo a tabela;
4.  pedir ao console que exiba o painel.

## 22.3 O que significa `width=100`?

É uma configuração de largura em caracteres para o painel.

Se o terminal tiver menos espaço horizontal que o solicitado, a
apresentação pode ficar apertada ou quebrar linhas. Em terminais
menores, pode ser melhor remover `width=100` e deixar o Rich ajustar o
painel ao espaço disponível.

------------------------------------------------------------------------

# PARTE III --- As alternativas comentadas no seu código

# 23. Alternativa com `Panel` e `str(c1)`

Código original comentado:

``` python
# console.print(
#     Panel(
#         str(c1),
#         title="[bold cyan]CARRINHO DE COMPRAS[/bold cyan]",
#         subtitle="[bold green]Resumo da compra[/bold green]",
#         border_style="cyan",
#         expand=False
#     )
# )
```

Como cada linha começa com `#`, nada disso é executado enquanto estiver
comentado.

Se removermos os comentários, essa alternativa cria um painel com o
texto produzido pelo método `__str__` do carrinho.

## 23.1 `console.print(`

Chama o método de impressão do console Rich.

## 23.2 `Panel(`

Cria um painel para envolver o conteúdo.

## 23.3 `str(c1),`

Aqui está uma diferença importante em relação à tabela.

`str(c1)` solicita ao Python a representação textual do carrinho.

Como `Carrinho` implementa `__str__`, o Python executa esse método e
recebe o texto com os produtos, a linha separadora e o total.

Assim, nessa alternativa, você reaproveita a apresentação textual que já
foi programada na classe.

## 23.4 `title=...`

``` python
title="[bold cyan]CARRINHO DE COMPRAS[/bold cyan]",
```

Define o título do painel. O Rich interpreta a marcação e exibe o título
em ciano e negrito.

## 23.5 `subtitle=...`

``` python
subtitle="[bold green]Resumo da compra[/bold green]",
```

Define o subtítulo do painel, com estilo verde e negrito.

## 23.6 `border_style="cyan"`

Define a cor da borda do painel.

## 23.7 `expand=False`

Solicita que o painel não se expanda para preencher toda a largura
disponível. Ele tende a se ajustar ao conteúdo, respeitando os limites
do terminal e outras configurações.

## 23.8 Fechamentos `)` e `)`

O primeiro fecha a chamada `Panel(...)`.

O segundo fecha a chamada `console.print(...)`.

É comum encontrar chamadas aninhadas. Cada abertura de parêntese precisa
ter seu fechamento correspondente.

# 24. Alternativa para exibir o segundo carrinho

Código comentado:

``` python
# console.print(
#     Panel(
#         str(c2),
#         title="[bold magenta]CARRINHO 2[/bold magenta]",
#         border_style="magenta",
#         expand=False
#     )
# )
```

É a mesma ideia da alternativa anterior, mas utiliza o objeto `c2`.

-   `str(c2)`: solicita a representação textual do segundo carrinho.
-   `title`: define o título `CARRINHO 2`.
-   `[bold magenta]`: deixa o título em negrito e magenta.
-   `border_style="magenta"`: deixa a borda magenta.
-   `expand=False`: evita expandir o painel para toda a largura
    disponível.

Como `c2 = c2 + c1` foi executado antes, `c2` também contém os três
produtos.

# 25. Alternativa usando `print(c1)` e `print(c2)`

No último bloco comentado havia:

``` python
# print(c1)
# print(c2)
```

Se essas linhas fossem ativadas e `print` fosse o `print` nativo do
Python:

-   `print(c1)` exibiria o texto retornado por `Carrinho.__str__`;
-   `print(c2)` faria o mesmo para o segundo carrinho.

O `print` nativo não cria bordas, cores ou tabelas Rich. Ele apenas
escreve o texto no terminal.

Se o nome `print` tiver sido importado de `rich`, a função do Rich será
utilizada e poderá interpretar as marcações de estilo.

------------------------------------------------------------------------

# PARTE IV --- Como o Python sabe quando iniciar o programa?

# 26. O bloco `if __name__ == "__main__":`

Código:

``` python
if __name__ == "__main__":
    main()
```

Esse bloco é uma forma convencional de definir o ponto de entrada de um
arquivo Python.

## 26.1 O que é `__name__`?

`__name__` é uma variável especial que o Python define em cada módulo.

Quando um arquivo é executado diretamente, o Python atribui a ele o
valor:

``` python
"__main__"
```

Quando um arquivo é importado por outro módulo, normalmente `__name__`
recebe o nome do módulo, sem a extensão `.py`.

## 26.2 O operador `==`

``` python
__name__ == "__main__"
```

`==` é o operador de comparação de igualdade.

Ele pergunta se o valor de `__name__` é igual ao texto `"__main__"`.

A comparação produz um valor booleano:

-   `True`, se forem iguais;
-   `False`, se forem diferentes.

## 26.3 A linha `if`

``` python
if __name__ == "__main__":
```

Leia assim:

"Se este arquivo estiver sendo executado diretamente, execute o bloco
indentado abaixo."

## 26.4 A chamada `main()`

``` python
main()
```

Os parênteses fazem a chamada da função.

É nesse momento que as instruções dentro de `main` são executadas em
sequência.

Se apenas definirmos:

``` python
def main():
    ...
```

a função fica definida, mas seu corpo não é executado automaticamente. É
preciso chamá-la.

------------------------------------------------------------------------

# PARTE V --- A execução completa, passo a passo

# 27. A ordem real do que acontece

Quando você executa:

``` bash
python main.py
```

o fluxo é o seguinte.

## Etapa 1 --- O Python começa a ler `main.py`

Ele encontra as importações do Rich e importa os recursos solicitados.

## Etapa 2 --- O Python importa `classes.py`

Ao encontrar:

``` python
from classes import Produto, Carrinho, formatar_dinheiro
```

o Python carrega o módulo `classes.py` e disponibiliza os nomes
solicitados.

As classes e a função são definidas. A definição de uma classe não cria
automaticamente produtos ou carrinhos.

## Etapa 3 --- A função `main` é definida

O Python encontra `def main():` e registra a função. O corpo ainda não é
executado nesse momento.

## Etapa 4 --- O bloco de entrada é avaliado

Como `main.py` foi executado diretamente, `__name__` é igual a
`"__main__"`.

A condição é verdadeira e `main()` é chamada.

## Etapa 5 --- O Console é criado

``` python
console = Console()
```

Uma instância do console Rich é guardada em `console`.

## Etapa 6 --- Os produtos são criados

As três chamadas a `Produto(...)` criam três instâncias com seus nomes e
preços.

## Etapa 7 --- Os carrinhos vazios são criados

As duas chamadas a `Carrinho()` criam dois objetos, cada um com sua
lista vazia.

## Etapa 8 --- Os produtos são adicionados a `c1`

Cada expressão `c1 + pX` aciona o método `__add__`.

O método cria um novo carrinho com a lista anterior mais o produto novo.
A atribuição guarda o novo objeto no nome `c1`.

## Etapa 9 --- O conteúdo de `c1` é combinado com `c2`

A expressão `c2 + c1` aciona a outra condição do método `__add__`, pois
`c1` é um `Carrinho`.

O método combina as duas listas e devolve um novo carrinho.

## Etapa 10 --- A tabela é criada

`Table(...)` cria a estrutura visual, com título, borda e configuração
de linhas.

## Etapa 11 --- As colunas são definidas

`add_column` cria os cabeçalhos Produto e Preço.

## Etapa 12 --- O laço percorre os produtos

O `for` lê cada elemento de `c1.produtos` e chama `add_row` para inserir
nome e preço na tabela.

## Etapa 13 --- A separação visual é criada

`add_section()` insere uma separação antes da linha final.

## Etapa 14 --- O total é calculado e adicionado

`c1.total` executa a propriedade, que soma os preços.
`formatar_dinheiro` converte o resultado para texto monetário.

## Etapa 15 --- O painel é criado e exibido

`Panel(...)` envolve a tabela. `console.print(...)` renderiza o painel
no terminal.

------------------------------------------------------------------------

# PARTE VI --- Código completo final

Os dois arquivos abaixo mantêm a lógica central do exercício: produtos
são adicionados com `+`, o carrinho implementa `__add__`, o total é uma
propriedade e a tabela é montada com Rich.

Foram feitas somente pequenas melhorias de organização:

-   removidas importações que não eram utilizadas;
-   substituído `from classes import *` por importações explícitas;
-   removida a segunda criação desnecessária de `Console`;
-   utilizado `produtos is not None` no construtor;
-   mantido o nome `Mause` como no código enviado, para não alterar
    silenciosamente seu dado.

## Arquivo 1 --- `classes.py`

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

## Arquivo 2 --- `main.py`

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

# PARTE VII --- Como executar os arquivos

## 28. Estrutura da pasta

Os dois arquivos devem ficar na mesma pasta:

``` text
projeto/
├── classes.py
└── main.py
```

O nome `classes.py` precisa corresponder ao nome utilizado na importação
do `main.py`.

## 29. Instalar a biblioteca Rich

No terminal, execute:

``` bash
pip install rich
```

O `pip` é o instalador de pacotes do Python. `install` solicita a
instalação e `rich` é o nome do pacote.

Se estiver utilizando um ambiente virtual, ative-o antes de instalar
para que o Rich seja instalado no ambiente correto.

## 30. Executar o programa

Dentro da pasta do projeto, execute:

``` bash
python main.py
```

O arquivo a executar é `main.py`, porque ele contém a função principal e
o bloco que chama `main()`.

`classes.py` é importado pelo arquivo principal. Ele define as classes e
a função de formatação, mas não inicia o fluxo do programa sozinho.

## 31. Possível problema com `locale`

Se a execução apresentar:

``` text
locale.Error: unsupported locale setting
```

isso significa que a localidade `'pt_BR.UTF-8'` solicitada não está
disponível com esse nome no ambiente atual.

Não é um erro do Rich nem da classe `Carrinho`. É uma questão da
configuração regional do sistema.

Nesse caso, verifique quais localidades estão instaladas no sistema
operacional ou adapte a função de formatação à plataforma utilizada.

------------------------------------------------------------------------

# PARTE VIII --- Conferindo se você entendeu

Use estas perguntas para revisar o funcionamento. Tente responder antes
de consultar as explicações anteriores.

1.  Qual é a diferença entre uma classe e um objeto?
2.  Quando `Produto('Notebook', 8500)` é executado, qual método especial
    é chamado?
3.  O que `self` representa dentro de `__init__`?
4.  Qual é a diferença entre o parâmetro `preco` e o atributo
    `self.pre`?
5.  Por que `print(p1)` utiliza o método `__str__`?
6.  O que `@property` muda na maneira de acessar `total`?
7.  O que a função `sum` está somando em
    `sum(p.pre for p in self.produtos)`?
8.  O que `isinstance(other, Produto)` verifica?
9.  Quando `c1 + p1` é executado, por que o método `__add__` é chamado?
10. Por que usamos `c1 = c1 + p1`, em vez de somente `c1 + p1`?
11. Qual é a diferença entre `self.produtos + [other]` e
    `self.produtos.append(other)`?
12. O que acontece quando `other` é um `Carrinho`?
13. Para que serve `raise TypeError`?
14. Qual é a função de `str(p)` dentro do `join`?
15. Por que o `for` é usado para preencher a tabela?
16. Qual é a diferença entre `Table` e `Panel`?
17. O que `console.print` faz?
18. Por que `c1.total` não usa parênteses?
19. Qual é a função do bloco `if __name__ == "__main__":`?
20. Qual arquivo deve ser executado para iniciar o programa?

## Gabarito resumido

1.  Classe é o modelo; objeto é uma instância criada a partir dele.
2.  `__init__`.
3.  A instância que está sendo inicializada.
4.  `preco` é o parâmetro; `self.pre` é o atributo guardado no objeto.
5.  Porque o mecanismo de impressão converte o objeto em texto.
6.  Permite acessar o método como propriedade, usando `c1.total`.
7.  Os preços `pre` de todos os produtos da lista.
8.  Se `other` é uma instância de `Produto` (ou de uma subclasse).
9.  Porque `__add__` define o comportamento de `+` para a classe.
10. Porque `__add__` devolve um novo carrinho e precisamos guardar esse
    resultado.
11. `+` cria uma lista concatenada; `append` modifica a lista existente.
12. O método concatena as listas dos dois carrinhos e cria outro
    carrinho.
13. Lança um erro quando o tipo recebido não é aceito.
14. Converte cada produto em texto.
15. Para percorrer todos os produtos sem repetir manualmente as
    instruções.
16. `Table` organiza os dados em linhas e colunas; `Panel` envolve
    conteúdo com uma moldura.
17. Renderiza o conteúdo no terminal.
18. Porque `total` é uma propriedade definida com `@property`.
19. Garante que `main()` seja chamada quando o arquivo é executado
    diretamente.
20. `main.py`.

------------------------------------------------------------------------

**Ideia central para guardar:** a classe `Produto` representa cada item;
a classe `Carrinho` administra uma lista desses itens; `__add__` define
como o sinal `+` trabalha com produtos e carrinhos; `total` calcula a
soma; `__str__` transforma os objetos em texto; e o Rich cuida da
apresentação visual no terminal.

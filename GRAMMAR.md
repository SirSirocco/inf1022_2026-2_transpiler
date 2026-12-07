# Gramática OrqLang

Este arquivo registra a gramática implementada pelo analisador sintático. A gramática está descrita em Extended Backus-Naur Form (EBNF).

## Gramática

```
programa   ::= INICIO comandos FIM
comandos   ::= comando { comando }
comando    ::= VAR ID = expr
             | SERVICO ID ( [ argumentos ] ) [ -> ID ]
             | IMPRIMIR expr
             | SE expr ENTAO comandos [ SENAO comandos ] FIM
             | REPITA expr VEZES comandos FIM
             | PARALELO chamadas FIM
argumentos ::= expr { , expr }
expr       ::= ID | NUM | STR | VERDADEIRO | FALSO
             | expr == expr
             | expr != expr
             | expr < expr
             | expr <= expr
             | expr > expr
             | expr >= expr
             | aritmetica
aritmetica ::= NUM
             | ID
             | ( aritmetica )
             | aritmetica + aritmetica
             | aritmetica - aritmetica
             | aritmetica * aritmetica
             | aritmetica / aritmetica
             | - aritmetica
chamadas   ::= chamada chamada { chamada }
chamada    ::= SERVICO ID ( [ argumentos ] ) -> ID
```

Não é necessário aninhar blocos em condicionais. Um condicional é delimitado por `FIM`.

## Terminais

| Lexema | Descrição |
| --- | --- |
| ID | Nome: letra ou `_`, seguido de letras, dígitos ou `_`. As palavras reservadas abaixo não são identificadores |
| NUM | Número não negativo: inteiro `\d+` ou decimal `\d+\.\d+` |
| STR | Cadeia entre aspas duplas. As aspas não fazem parte do valor |
| `=` | Atribuição |
| `+` | Adição |
| `-` | Subtração e menos unário na aritmética |
| `*` | Multiplicação |
| `/` | Divisão |
| `==` | Igualdade |
| `!=` | Diferença |
| `<` | Menor |
| `<=` | Menor ou igual |
| `>` | Maior |
| `>=` | Maior ou igual |
| `(` | Parêntese esquerdo |
| `)` | Parêntese direito |
| `,` | Separador de argumentos |
| `->` | Destino do retorno de um serviço |
| INICIO | Início do programa |
| FIM | Fim do programa |
| VAR | Declaração de variável |
| SERVICO | Chamada de serviço |
| IMPRIMIR | Impressão de um valor |
| VERDADEIRO | Booleano verdadeiro |
| FALSO | Booleano falso |
| SE | Início de um bloco condicional |
| ENTAO | Separa a condição dos comandos executados quando ela é verdadeira |
| SENAO | Início dos comandos executados quando a condição é falsa |
| REPITA | Início de um bloco repetido `expr` vezes |
| VEZES | Separa a contagem dos comandos de um bloco `REPITA` |
| PARALELO | Início de um bloco de serviços executados em paralelo. O bloco termina em FIM e contém pelo menos duas chamadas com destino |

Comentários iniciados por `#` seguem até o fim da linha e são ignorados. Espaços e tabulações são ignorados. Uma sequência de quebras de linha atualiza a contagem de linhas e não é devolvida como terminal.

## Precedência

Quando dois operadores disputam o mesmo operando, o de maior precedência é aplicado primeiro. Na lista abaixo, o item 1 tem a maior precedência e o item 5 a menor.

Assim, `2 + 3 * 4` vale `2 + (3 * 4)`, e `3 + 4 * -5` vale `3 + (4 * (-5))`.

1. Menos unário (`- aritmetica`) — associativo à direita.
2. `*` e `/` — associativos à esquerda.
3. `+` e `-` binários — associativos à esquerda.
4. `==`, `!=`, `<`, `<=`, `>` e `>=` — não associativos. Uma comparação encadeada, como `a < b < c`, é um erro de sintaxe.
5. `=` — associativo à direita.

Os parênteses, `( aritmetica )`, agrupam um valor aritmético de forma explícita.

## Restrições semânticas

É permitida a reatribuição de uma mesma variável por meio de `VAR`.

Em `SE expr ENTAO`, `expr` segue a regra de verdade do Python e não tem validação estática de tipo.

O `SENAO` pertence ao `SE` aberto mais próximo.

Em `REPITA expr VEZES`, `expr` deve produzir um inteiro não negativo. A contagem é avaliada uma única vez na entrada do bloco e não tem validação estática de tipo.

Em um bloco `PARALELO`, as variáveis de retorno das chamadas devem ser todas distintas.

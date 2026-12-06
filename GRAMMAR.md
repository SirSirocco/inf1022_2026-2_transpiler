# Gramática OrqLang

Este arquivo registra a gramática implementada pelo analisador sintático.

## Gramática

```
programa ::= INICIO comandos FIM

comandos ::= comando comandos
           | comando

comando ::= VAR ID = expr
          | IMPRIMIR expr
          | SERVICO ID ( )
          | SERVICO ID ( ) -> ID
          | SERVICO ID ( argumentos )
          | SERVICO ID ( argumentos ) -> ID
          | PARALELO chamadas FIM
          | REPITA expr VEZES comandos FIM

chamadas ::= chamada chamadas
           | chamada chamada

chamada ::= SERVICO ID ( ) -> ID
          | SERVICO ID ( argumentos ) -> ID

argumentos ::= argumento , argumentos
             | argumento

argumento ::= expr

expr ::= ID
       | NUM
       | STR
       | VERDADEIRO
       | FALSO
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
```

## Terminais

| Lexema | Descrição |
| --- | --- |
| NUM | Número não negativo: inteiro `\d+` ou decimal `\d+\.\d+` |
| ID | Nome: letra ou `_`, seguido de letras, dígitos ou `_`. As palavras reservadas abaixo não são identificadores |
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
| IMPRIMIR | Impressão de um valor |
| VERDADEIRO | Booleano verdadeiro |
| FALSO | Booleano falso |
| SERVICO | Chamada de serviço |
| PARALELO | Início de um bloco de serviços executados em paralelo. O bloco termina em FIM e contém pelo menos duas chamadas com destino |
| REPITA | Início de um bloco repetido `expr` vezes. `expr` deve produzir um inteiro não negativo. A contagem é avaliada uma única vez na entrada do bloco e não tem validação estática de tipo |
| VEZES | Separa a contagem dos comandos de um bloco `REPITA` |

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

Em um bloco `PARALELO`, as variáveis de retorno das chamadas devem ser todas distintas.

Em `REPITA expr VEZES`, `expr` deve produzir um inteiro não negativo.

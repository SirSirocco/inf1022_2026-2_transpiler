# Gramática OrqLang

Este arquivo registra a gramática implementada pelo analisador sintático.

## Gramática

```
programa ::= INICIO comandos FIM

comandos ::= comando comandos
           | comando

comando ::= VAR ID = expr
          | IMPRIMIR expr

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
| INICIO | Início do programa |
| FIM | Fim do programa |
| VAR | Declaração de variável |
| IMPRIMIR | Impressão de um valor |
| VERDADEIRO | Booleano verdadeiro |
| FALSO | Booleano falso |

Comentários iniciados por `#` seguem até o fim da linha e são ignorados. Espaços e tabulações são ignorados. Uma sequência de quebras de linha atualiza a contagem de linhas e não é devolvida como terminal.

## Precedência

Quando dois operadores disputam o mesmo operando, o de maior precedência é aplicado primeiro. Na lista abaixo, o item 1 tem a maior precedência e o item 4 a menor. Assim, `2 + 3 * 4` vale `2 + (3 * 4)`.

1. `*` e `/` — associativos à esquerda.
2. `+` e `-` — associativos à esquerda. O menos unário (`- aritmetica`) não tem entrada própria de precedência; a produção usa a precedência e a associatividade à esquerda de `-`.
3. `==`, `!=`, `<`, `<=`, `>` e `>=` — associativos à esquerda.
4. `=` — associativo à direita. Na gramática ocorre apenas em `VAR ID = expr`.

Os parênteses, `( aritmetica )`, agrupam um valor aritmético de forma explícita.

As comparações são produções de `expr`. Adição, subtração, multiplicação, divisão e menos unário são produções de `aritmetica`. Uma `expr` pode ser um valor `aritmetica`, então uma comparação pode receber um resultado aritmético em qualquer operando. Um operador aritmético combina apenas `aritmetica`. Os átomos são um `NUM` ou um `ID` cujo valor guardado é numérico, inteiro ou decimal. Uma cadeia ou um booleano nesse identificador é erro. Parênteses e operadores apenas agrupam esses números.

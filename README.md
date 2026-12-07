# inf1022_2026-2_transpiler

Transpilador de OrqLang para Python. Um arquivo `.orq` entra e um arquivo `.py` sai. O Python gerado chama a biblioteca de serviços do kit de orquestração.

## Requisitos

- Python 3.10 ou superior
- [PLY](https://ply.readthedocs.io/en/latest/ply.html#the-parser-out-file)

O kit já está em `OrqLang_Kit/orqlang-kit`. Ele não tem dependências e não deve ser alterado.

## Instalação

Na raiz deste repositório:

```powershell
python -m pip install -r requirements.txt
```

Para conferir:

```powershell
python -c "import ply.lex, ply.yacc"
```

## Uso

Ainda na raiz do repositório:

```powershell
python transpile.py caminho/programa.orq -o caminho/programa.py
```

Sem `-o`, o `.py` é gravado ao lado do `.orq`, com o mesmo nome. O caminho passado a `-o` precisa existir: um arquivo `.py` ou um diretório. Se for um diretório, o arquivo gerado recebe o nome da entrada.

## Executar o Python gerado

O arquivo gerado importa `runtime.servicos`. O Python precisa encontrar o kit:

```powershell
$env:PYTHONPATH = "OrqLang_Kit\orqlang-kit"
python caminho/programa.py
```

No bash:

```bash
PYTHONPATH=OrqLang_Kit/orqlang-kit python caminho/programa.py
```

## Testes

O script `tests/integrated/transpile_examples.py` gera os programas Python dos exemplos. O pytest executa os testes.

```powershell
python tests/integrated/transpile_examples.py
python -m pytest
```

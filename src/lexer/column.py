def find_column(input, token):
    return token.lexpos - input.rfind("\n", 0, token.lexpos)


def with_lexcolumn(tokenize):
    lexer = tokenize.__self__

    def wrapper():
        token = tokenize()
        if token is not None:
            token.lexcolumn = find_column(lexer.lexdata, token)
        return token

    return wrapper

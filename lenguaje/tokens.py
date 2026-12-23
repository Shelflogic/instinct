class Token:
    def __init__(self, valor, tipo, linea):
        self.valor = valor   
        self.tipo = tipo
        self.linea = linea

    def __repr__(self):
        return f"Token({self.tipo}, {self.valor}, {self.linea})"
    

def tokenizar(texto):
    tokens = []
    i = 0
    linea = 1
    simbolos = {
            "=" : "IGUAL",
            "+" : "MAS",
            "-" : "MENOS",
            "*" : "POR",
            "/" : "ENTRE",
            "(" : "ABRE",
            ")" : "CIERRA",
            "%" : "MODULO",
            "<" : "MENOR_QUE",
            ">" : "MAYOR_QUE",
            ":" : "DOS_PUNTOS",
            "," : "COMA"
            }

    simbolos_dobles = {
            "==" : "IGUAL_IGUAL",
            "!=" : "DISTINTO",
            "<=" : "MENOR_IGUAL",
            ">=" : "MAYOR_IGUAL"
            }

    palabras_reservadas = {
            "if" : "IF",
            "goto" : "GOTO",
            "and" : "AND",
            "or" : "OR",
            "not" : "NOT"
            }

    while i < len(texto):

        if texto[i] in (" ", "\t", "\r"):
            i += 1

        elif texto[i] == "\n":
            tokens.append(Token("\n", "FIN_LINEA", linea))
            linea += 1
            i += 1

        elif texto[i] == "#":
            while i < len(texto) and texto[i] != "\n":
                i +=1

        elif texto[i] == '"':
            i += 1
            cadena = ""
            while i < len(texto) and texto[i] != '"' and texto[i] != "\n":
                cadena += texto[i]
                i += 1
            if i < len(texto) and texto[i] == '"':
                i += 1
                tokens.append(Token(cadena, "TEXTO", linea))
            else:
                raise ValueError(f"Texto sin cerrar en la linea {linea}")


        elif i + 1 < len(texto) and texto[i:i+2] in simbolos_dobles:
            token = Token(texto[i:i+2], simbolos_dobles[texto[i:i+2]], linea)
            tokens.append(token)
            i += 2 

        elif texto[i] in simbolos:
            token = Token(texto[i], simbolos[texto[i]], linea)
            tokens.append(token)
            i += 1


        elif texto[i].isdigit():
            token = texto[i]
            i += 1
            while i < len(texto) and texto[i].isdigit():
                token += texto[i]
                i += 1

            token = Token(int(token), "NUMERO", linea)
            tokens.append(token)


        elif texto[i].isalpha() or texto[i] == "_":
            token = texto[i]
            i += 1
            while i < len(texto) and (texto[i].isalnum() or texto[i] == "_"):
                token += texto[i]
                i += 1

            if token in palabras_reservadas:
                token = Token(token, palabras_reservadas[token], linea)

            else:
                token = Token(token, "IDENT", linea)

            tokens.append(token)


        else: 
            raise ValueError(f"Carácter inesperado: '{texto[i]}' en posición {i}, en linea {linea}")

    return tokens




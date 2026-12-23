from lenguaje.ast_nodos import numero, variable, operacion_aritmetica, asignacion

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def actual(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        else:
            return None

    def consumir(self, tipo_esperado):
        tok = self.actual()
        if tok != None and tok.tipo == tipo_esperado:
            self.pos += 1
            return tok
        else:
            raise SyntaxError("Se esperaba {tipo_esperado}, pero llegó {tok}")

    def parsear_primario(self):
        tok = self.actual()
        if tok is None:
            raise SyntaxError("expresion incompleta")

        elif tok.tipo == "NUMERO":
            self.consumir("NUMERO")
            return numero(tok.valor)

        elif tok.tipo == "IDENT":
            self.consumir("IDENT")
            return variable(tok.valor)

        elif tok.tipo == "ABRE":
            self.consumir("ABRE")
            nodo = self.parsear_suma()
            self.consumir("CIERRA")
            return nodo
        else:
            raise SyntaxError(f"Token inesperado: {tok}")


    def parsear_producto(self):
        izquierda = self.parsear_primario()
        while self.actual() != None and self.actual().tipo in ("POR", "ENTRE"):
            op = self.consumir(self.actual().tipo)
            derecha = self.parsear_primario()
            izquierda = operacion_aritmetica(op.valor, izquierda, derecha)
        return izquierda


    def parsear_suma(self):
        izquierda = self.parsear_producto()
        while self.actual() != None and self.actual().tipo in ("MAS", "MENOS"):
            op = self.consumir(self.actual().tipo)
            derecha = self.parsear_producto()
            izquierda = operacion_aritmetica(op.valor, izquierda, derecha)
        return izquierda


    def parsear_asignacion(self):
        destino = self.consumir("IDENT")
        self.consumir("IGUAL")
        expre = self.parsear_suma()
        if self.actual() != None:
            raise SyntaxError("error de sintaxis")
        return asignacion(destino.valor, expre)

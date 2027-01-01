from lenguaje.ast_nodos import numero, texto, variable, llamada_funcion, menos_unario, negacion_logica, operacion_aritmetica, operacion_comparacion, operacion_logica, asignacion, salto, salto_condicional, llamada_accion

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
            if tok != None:
                linea = tok.linea
            else:
                linea = "final del archivo"
            raise SyntaxError(f"Se esperaba {tipo_esperado}, pero llegó {tok}, linea {linea}")

    def parsear_primario(self):
        tok = self.actual()
        if tok is None:
            raise SyntaxError("expresion incompleta")

        elif tok.tipo == "TEXTO":
            self.consumir("TEXTO")
            return texto(tok.valor)

        elif tok.tipo == "NUMERO":
            self.consumir("NUMERO")
            return numero(tok.valor)

        elif tok.tipo == "IDENT":
            tok = self.consumir("IDENT")
            if self.actual() != None and self.actual().tipo == "ABRE":
                self.consumir("ABRE")
                argumentos = []
                if self.actual() != None and self.actual().tipo != "CIERRA":
                    argumentos.append(self.parsear_expresion())
                    while self.actual() != None and self.actual().tipo == "COMA":
                        self.consumir("COMA")
                        argumentos.append(self.parsear_expresion())
                self.consumir("CIERRA")
                return llamada_funcion(tok.valor, argumentos)
            else:
                return variable(tok.valor)

        elif tok.tipo == "ABRE":
            self.consumir("ABRE")
            nodo = self.parsear_expresion()
            self.consumir("CIERRA")
            return nodo
        else:
            raise SyntaxError(f"Token inesperado: {tok}")


    def parsear_producto(self):
        izquierda = self.parsear_unario()
        while self.actual() != None and self.actual().tipo in ("POR", "ENTRE", "MODULO"):
            op = self.consumir(self.actual().tipo)
            derecha = self.parsear_unario()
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
        expre = self.parsear_expresion()
        return asignacion(destino.valor, expre)





    def parsear_expresion(self):
        return self.parsear_or()



    def parsear_or(self):
        izquierda = self.parsear_and()
        while self.actual() != None and self.actual().tipo == "OR":
            op = self.consumir(self.actual().tipo)
            derecha = self.parsear_and()
            izquierda = operacion_logica(op.valor, izquierda, derecha)
        return izquierda



    def parsear_and(self):
        izquierda = self.parsear_comparacion()
        while self.actual() != None and self.actual().tipo == "AND":
            op = self.consumir(self.actual().tipo)
            derecha = self.parsear_comparacion()
            izquierda = operacion_logica(op.valor, izquierda, derecha)
        return izquierda



    def parsear_comparacion(self):
        izquierda = self.parsear_suma()
        while self.actual() != None and self.actual().tipo in ("MENOR_QUE", "MENOR_IGUAL", "MAYOR_QUE", "MAYOR_IGUAL", "IGUAL_IGUAL", "DISTINTO"):
            op = self.consumir(self.actual().tipo)
            derecha = self.parsear_suma()
            izquierda = operacion_comparacion(op.valor, izquierda, derecha)
        return izquierda
        

    def parsear_unario(self):
        tok = self.actual()
        if tok != None and tok.tipo == "MENOS":
            self.consumir("MENOS")
            operando = self.parsear_unario()
            return menos_unario("-", operando)

        elif tok != None and tok.tipo == "NOT":
            self.consumir("NOT")
            operando = self.parsear_unario()
            return negacion_logica("not", operando)

        else:
            return self.parsear_primario()



    def espiar(self, salto):
        if self.pos + salto < len(self.tokens):
            return self.tokens[self.pos + salto]
        else:
            return None

    def saltar_lineas_vacias(self):
        while self.actual() != None and self.actual().tipo == "FIN_LINEA":
            self.pos += 1

    def consumir_fin_linea(self):
        if self.actual() != None:
            self.consumir("FIN_LINEA")


    def parsear_argumentos(self):
        self.consumir("ABRE")
        argumentos = []
        if self.actual() != None and self.actual().tipo != "CIERRA":
            argumentos.append(self.parsear_expresion())
            while self.actual() != None and self.actual().tipo == "COMA":
                self.consumir("COMA")
                argumentos.append(self.parsear_expresion())
        self.consumir("CIERRA")
        return argumentos

    def parsear_cuerpo(self):
        instrucciones = []
        etiquetas = {}
        while self.actual() != None:
            self.saltar_lineas_vacias()
            if self.actual() is None:
                break
            tok = self.actual()
            linea = tok.linea

            if tok.tipo == "GOTO":
                self.consumir("GOTO")
                etique = self.consumir("IDENT")
                sentencia = salto(etique.valor)

            elif tok.tipo == "IF":
                self.consumir("IF")
                cond = self.parsear_expresion()
                self.consumir("GOTO")
                etique = self.consumir("IDENT")
                sentencia = salto_condicional(cond, etique.valor)

            elif tok.tipo == "IDENT":
                siguiente = self.espiar(1)
                if siguiente is None:
                    raise SyntaxError(f"Línea incompleta en '{tok.valor}', linea {linea}")
                
                if siguiente.tipo == "DOS_PUNTOS":
                    etique = self.consumir("IDENT")
                    self.consumir("DOS_PUNTOS")
                    if etique.valor in etiquetas:
                        raise SyntaxError(f"Etiqueta duplicada en la linea {linea}")
                    else:
                        etiquetas[etique.valor] = len(instrucciones)
                        self.consumir_fin_linea()
                        continue

                elif siguiente.tipo == "IGUAL":
                    sentencia = self.parsear_asignacion()

                elif siguiente.tipo == "ABRE":
                    nombre_tok = self.consumir("IDENT")
                    args = self.parsear_argumentos()
                    sentencia = llamada_accion(nombre_tok.valor, args)

                else:
                    raise SyntaxError(f"error de sintaxis en {tok.valor}, linea {linea}")
            else:
                raise SyntaxError(f"error de sintaxis en {tok.valor}, linea {linea}")
            sentencia.linea = linea
            instrucciones.append(sentencia)
            self.consumir_fin_linea()
        return instrucciones, etiquetas
    

            

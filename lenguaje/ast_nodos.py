import operator



class NodoAST:
    pass

class Expresion(NodoAST):
    pass

class Sentencia(NodoAST):
    pass





class numero(Expresion):
    def __init__(self, valor):
        self.valor = valor

    def evaluar(self, variables):
        return self.valor
    




class variable(Expresion):
    def __init__(self, nombre):
        self.nombre = nombre

    def evaluar(self, variables):
        if self.nombre not in variables:
            raise RuntimeError(f"Variable no definida: {self.nombre}")
        else:
            return variables[self.nombre]





class operacion_binaria(Expresion):
    def __init__(self, operador, izquierda, derecha):
        self.operador = operador
        self.izquierda = izquierda
        self.derecha = derecha




class operacion_aritmetica(operacion_binaria):
    operadores = {
                    "+" : operator.add,
                    "-" : operator.sub,
                    "*" : operator.mul,
                    "/" : operator.floordiv,
                    "%" : operator.mod
                  }

    def evaluar(self, variables):
        izq = self.izquierda.evaluar(variables)
        der = self.derecha.evaluar(variables)
        if not isinstance(izq, int) or not isinstance(der, int):
            raise RuntimeError(f"El operador '{self.operador}' solo acepta enteros")
        if self.operador in ("%", "/") and der == 0:
            raise RuntimeError("División por cero")
        return self.operadores[self.operador](izq, der)



class operacion_comparacion(operacion_binaria):
    operadores = {
                    "<" : operator.lt,
                    "<=" : operator.le,
                    ">" : operator.gt,
                    ">=" : operator.ge,
                    "==" : operator.eq,
                    "!=" : operator.ne
                  }

    def evaluar(self, variables):
        izq = self.izquierda.evaluar(variables)
        der = self.derecha.evaluar(variables)
        if type(izq) != type(der):
            raise RuntimeError("Comparacion entre dos tipos diferentes")

        if self.operador in ("<", "<=", ">", ">=") and (not isinstance(izq, int) or not isinstance(der, int)):
            raise RuntimeError("El texto solo admite == o !=")

        return int(self.operadores[self.operador](izq, der))



class operacion_logica(operacion_binaria):
    def evaluar(self, variables):
        izq = self.izquierda.evaluar(variables)

        if self.operador == "and":
            if not izq:
                return 0
            else:
                if self.derecha.evaluar(variables):
                    return 1
                else:
                    return 0

        if self.operador == "or":
            if izq:
                return 1
            else:
                if self.derecha.evaluar(variables):
                    return 1
                else:
                    return 0







class asignacion(Sentencia):
    def __init__(self, destino, expresion):
        self.destino = destino
        self.expresion = expresion

    def ejecutar(self, variables):
        valor = self.expresion.evaluar(variables)
        variables[self.destino] = valor




def imprimir_arbol(nodo, nivel):
    espacios = "    " * nivel

    if isinstance(nodo, numero):
        print (f"{espacios}Numero: {nodo.valor}")

    elif isinstance(nodo, asignacion):
        print (f"{espacios}Asignacion: {nodo.destino}")
        imprimir_arbol(nodo.expresion, nivel + 1)

    elif isinstance(nodo, variable):
        print (f"{espacios}Variable: {nodo.nombre}")

    elif isinstance(nodo, operacion_binaria):
        print (f"{espacios}Operacion: {nodo.operador}")
        imprimir_arbol(nodo.izquierda, nivel + 1)
        imprimir_arbol(nodo.derecha, nivel + 1)



class texto(Expresion):
    def __init__(self, valor):
        self.valor = valor

    def evaluar(self, variables):
        return self.valor




class operacion_unaria(Expresion):
    def __init__(self, operador, operando):
        self.operador = operador
        self.operando = operando

class menos_unario(operacion_unaria):
    def evaluar(self, variables):
        valor = self.operando.evaluar(variables)
        if isinstance(valor, int):
            return -valor
        else:
            raise RuntimeError("Se esperaba un entero")

class negacion_logica(operacion_unaria):
    def evaluar(self,variables):
        valor = self.operando.evaluar(variables)
        if valor in (0, ""):
            return 1
        else:
            return 0

class llamada_funcion(Expresion):
    def __init__(self, nombre, argumentos):
        self.nombre = nombre
        self.argumentos = argumentos

    def evaluar(self, variables):
        pass




class salto(Sentencia):
    def __init__(self, etiqueta):
        self.etiqueta = etiqueta

    def ejecutar(self, variables):
        pass

class salto_condicional(Sentencia):
    def __init__(self, condicion, etiqueta):
        self.condicion = condicion
        self.etiqueta = etiqueta

    def ejecutar(self, variables):
        pass

class llamada_accion(Sentencia):
    def __init__(self, nombre, argumentos):
        self.nombre = nombre
        self.argumentos = argumentos

    def ejecutar(self, variables):
        pass
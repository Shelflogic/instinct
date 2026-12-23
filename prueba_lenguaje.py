from lenguaje.tokens import tokenizar
from lenguaje.parser import Parser
from lenguaje.ast_nodos import imprimir_arbol


# Prueba 1: con paréntesis -> (34 + 4) * 2 = 76
tokens = tokenizar("resultado = (34 + 4) * x")
arbol = Parser(tokens).parsear_asignacion()
imprimir_arbol(arbol, 0)

memoria = {"x": 2}
arbol.ejecutar(memoria)
print("Memoria 1:", memoria)

print("-" * 30)

# Prueba 2: sin paréntesis -> 34 + (4 * 2) = 42
tokens2 = tokenizar("resultado = 34 + 4 * x")
arbol2 = Parser(tokens2).parsear_asignacion()
imprimir_arbol(arbol2, 0)

memoria2 = {"x": 2}
arbol2.ejecutar(memoria2)
print("Memoria 2:", memoria2)
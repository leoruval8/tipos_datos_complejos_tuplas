#Leonel Antonio Ruvalcaba Ramírez
#Perla Torres
#Manuel Quintero
#Nayeli Rodriguez

# Una tupla es es una colección de elementos ordenada, que puede contener diferentes tipos de datos, similar a una lista, pero con la característica fundamental de ser inmutable.
# Las tuplas se definen separando sus elementos con comas y generalmente encerrados entre paréntesis ().
# Las tuplas pueden ser de tipos mixtos (enteros, cadenas, flotantes, etc.) y estar anidadas entre sí.
# Pueden contener valores duplicados o repetidos.
# Basic example
import collections #Es un módulo de la librería estándar de Python (no necesitas instalar nada).
                #Contiene estructuras de datos avanzadas, además de las básicas (list, dict, set, tuple).

point = collections.namedtuple("point", ["x", "y"])#Se le asigna un nombre a la tupla.
p = point(4, 8) #Le damos un valor
print(p[0], p[1]) #Podemos acceder por índice
print(p.x) #imprimimos el valor al primer elemento (x)
print(p.y) #imprimimos el valor al primer elemento (y)
print(p.x, p.y) #también podemos acceder de esta forma

#Las Tuplas también pueden ser anidadas
tupla = 1, 2, ('a', 'b'), 3
print(tupla)       #(1, 2, ('a', 'b'), 3), se imprime toda la tupla.
#Esto puede ser una tupla anidada
print(tupla[2][0]) #a, accede al primer elemento ("a", "b").
print(tupla[3])
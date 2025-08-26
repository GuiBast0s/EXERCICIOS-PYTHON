#EXERCICIO 5 
filmes = {}

filmes["Batman: O Cavaleiro das Trevas"] = {
    "vilao": "Coringa",
    "ano": 2008
}

filmes["Vingadores: Guerra Infinita"] = {
    "vilao": "Thanos",
    "ano": 2018
}

filmes["Homem-Aranha 2"] = {
    "vilao": "Dr. Octopus",
    "ano": 2004
}

filmes["Star Wars: O Império Contra-Ataca"] = {
    "vilao": "Darth Vader",
    "ano": 1980
}

filmes["O Rei Leão"] = {
    "vilao": "Scar",
    "ano": 1994
}

print(filmes)

#EXERCICIO 6

notas = (10, 4, 6, 5)
    


def mediaAritimetica(notas) :
    media = sum(notas)/ len(notas)
    return media


print(mediaAritimetica(notas))

#EXERCICIO 7

import random

lista = [random.randint(1, 10) for _ in range(10)]


def elementosUnicos(lista) :
    unicos = []
    for i in lista :
        if  lista.count(i) == 1 :
            unicos.append(i)
    return unicos
print("Lista original:", lista)
print("Elementos únicos:",  elementosUnicos(lista))

#EXERCICIO 8

import random

lista = [random.randint(1, 10) for _ in range(10)]


def elementosDuplicados(lista) :
    duplicados = []
    for i in lista :
        if  lista.count(i) == 2 and i not in duplicados:
            duplicados.append(i)
    return duplicados
print("Lista original:", lista)
print("Elementos duplicados:",  elementosDuplicados(lista))


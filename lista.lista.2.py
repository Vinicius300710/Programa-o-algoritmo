import random

lista = []
par = []
impar = []

for i in range(20):
    numero = (random.randint(1, 100))
    lista.append(numero)

    if numero % 2 == 0:
        par.append(numero)
    else:
        impar.append(numero)
        
print("Lista:", lista)
print("Lista PAR:", par)
print("Lista ÍMPAR:", impar)

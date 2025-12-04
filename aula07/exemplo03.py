lista_numeros = []

for n in range(5):
    num = input('Inofmre o número: ') 
    lista_numeros.append(num)

print(lista_numeros[0])
lista_numeros[0] = 22 # Altera o valor do índice 0
lista_numeros.pop()   # Deleta o último - qd coloquei -2 deletou o penulto (de trás para frente) e assim vai, se tiver vazio () significa -1
lista_numeros.remove(30)   #deleta pelo valor digitado especificamente
# del lista_numeros[0]   #deleta pelo valor digitado especificamente
lista_numeros.clear()
print(lista_numeros)


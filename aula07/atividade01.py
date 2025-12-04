# Calcular a nota escolar de 5 estudantes. Verificar se cada um obteve uma média maior que 7, o que é considerado como aprovação
# Requisito: Armazenar as notas em um estrutura de armazenamento e usar um for para realizar  repetição e os cálculos.
# Objetivos:
# 1 - Armazenar as notas dos estudantes em uma lista
# 2 - calcular a média de cada estudante
# 3 - verificar se a média é maior/igual a 7 (aprovado ou reprovado)
# 4 - exibir os resultados parta cada estudante.

lista_notas = []

for n in range(5):
    num = float(input('Informe a nota: '))
    lista_notas.append(num)

# print(lista_notas)

for numero in lista_notas:
    if numero >= 7:
        print('Aprovado')   
    else:
        print('Reprovado') 




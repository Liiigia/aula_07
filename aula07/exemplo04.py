# Dicionário
# Estrutura chave e valor.
# Símbolo {}
# notas = {} # Dicionário vazio
# notas['Matemática'] = 8.5
# notas['Português'] = 7.0
# notas['História'] = 9.2             # diferencia letras maiusculas e minusculas, acento

# notas['Matemática'] = 8.0      # trocar valores                   ## vê pq deu errro
# notas['Geografia'] = 9.9       # trocar uma materia ou adicionar
# del notas['História']
# print(notas)

    
livros = {}
lista_cadastro = []

# Cadastro em dicionários
for i in range(3):
    titulo = input('\nInforme o Título: ')    # usa o \n para quebrar linha
    autor = input('\nInforme o Autor: ')
    ano = int(input('\nInforme o Ano: '))
    genero = input('\nInforme o Genero: ')

    livros = {
        'Título': titulo,
        'Autor': autor,
        'Ano': ano,
        'Genero': genero
     }

lista_cadastro.append(livros)   
print(f'Livro {i+1} Cadastrado ')
previsoes = ['Ensolarado', 'Nublado', 'chuvoso', 'Tempestade', 'Ensolarado']
print(previsoes)

PREVISAO_FELIZ = 'Ensolarado'
# p = previsão no singular
for p in previsoes:
    # print(p)

    if p == PREVISAO_FELIZ:
        print("Aproveite para passear")
    else:
        print("Não esquecer o guarda chuva")

    
   #OBS: 
# for p in previsoes: 
#     print(p)
#     input()  # Quando coloco input, os previsões aparecem separadamente, 1 por um conforme dou enter, caso contrário aparecerá tds de uma vez


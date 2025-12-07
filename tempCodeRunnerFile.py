nota01=float(input('Digite sua primeira nota:'))
nota02=float(input('Digite sua segunda nota'  ))
nota03=float(input('Digite sua terceita nota: '))
nota04=float(input('Digite sua quarta nota: '))
media=(nota01+nota02+nota03+nota04)/4
print(f'Sua média foi {media}')
if media>=7:
    print('Aprovado')
elif media>=5:
    print('Recuperaão')  
else:
    print('Reprovado')   
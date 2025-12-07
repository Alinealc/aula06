##Processar nota de 10 estudantes, para cada aluno o programa deve
#solicitar as 4 notas (uma a uma), calcular a média e apresentar a regra de aprovação
     
for i in range(10):
    nota01=float(input('Digite sua primeira nota: '))
    nota02=float(input('Digite sua segunda nota: '))
    nota03=float(input('Digite sua terceira nota: '))
    nota04=float(input('Digite sua quarta nota: '))
    media=(nota01+nota02+nota03+nota04)/4
if media>= 7:
    print('Aprovado')
elif media>=5:
    print('Recuperação') 
else:
    print('Reprovado')      



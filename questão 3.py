d=int(input('Escreva quantos dias: '))
h=int(input('Escreva quantas horas: '))
m=int(input('Escreva quantos minutos: '))
s=int(input('Escreva quantos segundos: '))

ts=(d*24*60*60)+(h*60*60)+(m*60)+s

print(f'O seu total de segundos é: {ts}s')

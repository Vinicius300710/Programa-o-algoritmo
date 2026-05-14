salario=float(input('Escreva seu salário: '))
aumentop=float(input('Escreva seu aumento em %: '))
aumento=aumentop/100*salario

salarioatual=salario+aumento

print(f'O seu novo salário é de {salarioatual}R$')

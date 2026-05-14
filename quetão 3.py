p = float(input('Digite o peso do peixe em kg: '))

if p <= 50:
    print('Você não foi multado')
else:
    pa = p - 50
    valormulta = pa * 4
    print(f'Você foi multado, com valor de R${valormulta}')

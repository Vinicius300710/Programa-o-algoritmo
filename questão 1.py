lado1 = int(input('Escreva o valor do primeiro lado: '))
lado2 = int(input('Escreva o valor do segundo lado: '))
lado3 = int(input('Escreva o valor do terceiro lado: '))

if lado1 < lado2 + lado3:
    print('É um triângulo')
elif lado2 < lado1 + lado3:
    print('É um triângulo')
elif lado3 < lado1 + lado2:
    print('É um triângulo')
else:
    print('Não é um triângulo')

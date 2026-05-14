mercadoria=float(input('Escreva o preço do produto: '))
descontop=float(input('Escreva o desconto em %: '))
desconto=descontop/100*mercadoria

valorfinal=mercadoria-desconto

print(f'O desconto será de: {desconto}R$, e o preço a pagar será: {valorfinal}R$')

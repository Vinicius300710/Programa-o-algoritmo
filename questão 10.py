cigarro = int(input('Quantos cigarros você fuma por dia? '))
anos = int(input('Por quantos anos você fumou? '))
cigarrototal = anos * 365 * cigarro
tempo = cigarrototal * 10
dias = tempo / 60 / 24
print(f'Você perdeu {dias} dias de vida')



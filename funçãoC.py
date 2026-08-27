p = []

def par(x):
    if x % 2 == 0:
        if x % 7 == 0:
            p.append(x)

for z in range(1067, 3627):
    par(z)

p = len(p)

print(p)

import random

x = []
y = []

for i in range(10):
    x.append(random.randint(1, 100))
    y.append(random.randint(1, 100))

z = []

for i in range(10):
    z.append(x[i])
    z.append(y[i])

print(x)
print(y)
print(z)

s = []
def n(x):
    x = str(x)
    if '2' in x and '7' not in x:
        s.append(x)

for i in range(18644, 33087):
    n(i)

print(len(s))

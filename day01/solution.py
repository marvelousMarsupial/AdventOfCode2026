# Part One

f = open("input.txt", "r")

data = []

while True:
    line = f.readline()
    if not line:
        break
    data.append(int(line))

f.close()

d = dict()

for i in data:
    if i in d:
        d[i] += 1
    else:
        d[i] = 1

a = sorted(d, key=d.get, reverse=True)[:3]
print('Part One')
print(a[0]*a[1]*a[2])
print('\n')

# Part Two
b = sorted(d, key=d.get)[:3]
print('Part Two')
print(b[0]*b[1]*b[2])

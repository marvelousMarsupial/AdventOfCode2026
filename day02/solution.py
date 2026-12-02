# Part One

file = open("input.txt", "r")
inputString = file.read()
inputString = inputString[:-1]
inputString = 'r' + inputString
file.close()

locations = {
        'ro': 1, 'ry': 2, 'rg': 3, 'rb': 4, 'rv': 5, 'rr': 6,
        'oy': 1, 'og': 2, 'ob': 3, 'ov': 4, 'or': 5, 'oo': 6,
        'yg': 1, 'yb': 2, 'yv': 3, 'yr': 4, 'yo': 5, 'yy': 6,
        'gb': 1, 'gv': 2, 'gr': 3, 'go': 4, 'gy': 5, 'gg': 6,
        'bv': 1, 'br': 2, 'bo': 3, 'by': 4, 'bg': 5, 'bb': 6,
        'vr': 1, 'vo': 2, 'vy': 3, 'vg': 4, 'vb': 5, 'vv': 6
        }

counter = 0

for i in range(len(inputString) - 1):
    counter += int(locations[inputString[i] + inputString[i+1]]) 

print('Part one')
print(counter)


# Part Two

newProgram = ""
r = inputString.count('r')
o = inputString.count('o')
y = inputString.count('y')
g = inputString.count('g')
b = inputString.count('b')
v = inputString.count('v')

patern = 'roygbv'

for i in range(r):
    newProgram += 'r'
    
for i in range(v):
    newProgram += 'v'

for i in range(b):
    newProgram += 'b'

for i in range(g):
    newProgram += 'g'

for i in range(y):
    newProgram += 'y'

for i in range(o):
    newProgram += 'o'

inputString = newProgram
counter = 0

for i in range(len(inputString) - 1):
    counter += int(locations[inputString[i] + inputString[i+1]]) 

print('Part Two')
print(counter)

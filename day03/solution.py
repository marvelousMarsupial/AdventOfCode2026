# Part One 

f = open("input.txt", "r")

forest = []

while True:
    line = f.readline()
    if not line:
        break
    forest.append(list(line[:-1]))

f.close()

forest = forest[:-1]

tree, count = '#', 0
rows, colloum = len(forest), len(forest[0])

for i, row in enumerate(forest):
    for j, spot in enumerate(row):
        if spot == tree:
            for l in range(j+1, len(row)):
                if row[l] == tree:
                    hight = i+(l-j)
                    if hight < rows:
                        if forest[hight][j] == tree and forest[hight][l] == tree:
                            count += 1
        
print('Part One')
print(count)

# Part Two

s = set()
counter = 0

for i in range(len(forest)):
    for j in range(len(forest[0])):
        if forest[i][j] == tree:
            s.add((i, j))

for i in s:
    for j in s:
        if i != j:
            r = j[0] - i[0] 
            c = j[1] - i[1]

            if (i[0] + c, i[1] - r) in s and (j[0] + c, j[1] - r) in s:
                counter += 1
print('Part Two')
print(counter // 4)

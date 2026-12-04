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

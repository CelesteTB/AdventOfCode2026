def part1():
    file = open("day3input.txt")
    forest = {}
    rowNum = 0
    amountOfSquares = 0
    for line in file:
        forest[rowNum] = line.strip()
        rowNum += 1
    for key in forest:
        charIndex = 0 
        row = forest[key]
        for char in row:
            if (char == '#'):
                spaceFromTree = 1
                for i in range(charIndex+1,len(row)):
                    current = row[i]
                    if(current == '#'):
                        if(key+spaceFromTree < len(forest)):
                            if(forest[key+spaceFromTree][charIndex] == '#' and forest[key+spaceFromTree][charIndex+spaceFromTree] == '#'):
                                amountOfSquares+=1
                    spaceFromTree+=1        
            charIndex +=1
    print("The amount of square are: ", amountOfSquares)


def part2():
    file = open("day3input.txt")
    forest = {}
    rowNum = 0
    amountOfSquares = 0
    treeList = []
    for line in file:
        forest[rowNum] = str(line.strip())
        rowNum += 1

    for key in forest:
        lastFound = -1
        for key2 in forest:
            curRow = str(forest[key2])
            while(curRow.count('#',lastFound+1) > 1):
                treeList.append((curRow.index('#',lastFound+1),key))
                lastFound = curRow.index('#',lastFound+1)
    for i in treeList:
        xShift = 0
        yShift = 0
        currenti = treeList.index(i)
        for tree in treeList[:currenti+1]:
            xShift = abs(i[0]-tree[0])
            yShift = abs(i[1]-tree[1])
            if(i[0]+yShift < len(forest)-1 and i[1]+xShift < len(forest)-1 and tree[0]+yShift < len(forest)-1 and tree[1]+xShift < len(forest)-1): 
                if(forest[i[0]+yShift][i[1]+xShift] == '#' and forest[tree[0]+yShift][tree[1]+xShift] == '#'):
                    amountOfSquares +=1
    print("The amount of squares are: ", amountOfSquares)                


                



part2()
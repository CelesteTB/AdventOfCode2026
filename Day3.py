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
    for key2 in forest:
        curRow = str(forest[key2])
        lastFound = -1
        while(curRow.count('#',lastFound+1) > 0):
            treeList.append((curRow.index('#',lastFound+1),key2))
            lastFound = curRow.index('#',lastFound+1)

    forestLength = len(forest)        
    foundSquares = []                
    for i in treeList:
        xShift = 0
        yShift = 0
        currenti = treeList.index(i)
        for tree in treeList[currenti+1:]:
            xShift = i[0]-tree[0]
            yShift = abs(i[1]-tree[1])
            if (yShift == 0):
                if(i[1]+abs(xShift) < len(forest)):
                    tree3 = (i[0]+yShift,i[1]+abs(xShift))
                    tree4 = (tree[0]+yShift,tree[1]+abs(xShift))
                    if(forest[tree3[1]][tree3[0]] == "#" and forest[tree4[1]][tree4[0]] == "#"):
                        if(sorted([i,tree,tree3,tree4]) not in foundSquares):
                            amountOfSquares +=1
                            foundSquares.append(sorted([i,tree,tree3,tree4]))
            else:
                if(xShift < 0):
                    if(tree[1]+abs(xShift) < forestLength and i[1]+ abs(xShift) < forestLength and tree[0]-yShift > -1 and i[0]-yShift > -1):
                        tree3 = (i[0]-yShift,i[1]+abs(xShift))
                        tree4 = (tree[0]-yShift,tree[1]+abs(xShift))
                        if(forest[tree3[1]][tree3[0]] == "#" and forest[tree4[1]][tree4[0]] == "#"):
                            if(sorted([i,tree,tree3,tree4]) not in foundSquares):
                                amountOfSquares +=1
                                foundSquares.append(sorted([i,tree,tree3,tree4]))
                else:
                    if(i[1]+xShift < forestLength and i[0]+yShift < forestLength and tree[1]+xShift < forestLength and tree[0]+yShift < forestLength): 
                        tree3 = (i[0]+yShift,i[1]+xShift)
                        tree4 = (tree[0]+yShift,tree[1]+xShift)
                        if(forest[tree3[1]][tree3[0]] == "#" and forest[tree4[1]][tree4[0]] == "#"):
                            if(sorted([i,tree,tree3,tree4]) not in foundSquares):
                                amountOfSquares +=1
                                foundSquares.append(sorted([i,tree,tree3,tree4]))
                    
                        
    print("The amount of squares are: ", amountOfSquares)                


                



part2()
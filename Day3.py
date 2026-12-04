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
                for i in range(charIndex+1,len(row)-charIndex-1):
                    current = row[i]
                    if(current == '#'):
                        if(key+spaceFromTree < len(forest)):
                            if(forest[key+spaceFromTree][charIndex] == '#' and forest[key+spaceFromTree][charIndex+spaceFromTree] == '#'):
                                amountOfSquares+=1
                    spaceFromTree+=1        
            charIndex +=1
    print("The amount of square are: ", amountOfSquares)


part1()
'''
Advent of Code 2025 - Day 1
"The Elves have good news and bad news."
'''

# We always start at 50.
dialPos = 50
zeroCount = 0
#lineCount = 0

# Open the input file
#inFile = open("files\example.txt", "r")
inFile = open("files\day_1_input.txt", "r")

# Read the file line by line
for line in inFile:
    sLine = line.strip()
    # For each line in the file, we either add or subtract from our number 
    #  based on the L or R in front of the #
    turnDir = sLine[0]
    turnDist = int(sLine[1:])
    #lineCount += 1
    if turnDir == 'L':
        dialPos = dialPos - turnDist
        if(dialPos < 0):
            while(dialPos < 0):
                dialPos += 100
        if dialPos == 0:
            zeroCount += 1
    
    if turnDir == 'R':
        dialPos = dialPos + turnDist
        if(dialPos > 99):
            while(dialPos > 99):
                dialPos -= 100
        if dialPos == 0:
            zeroCount += 1

    #print("Direction: " + turnDir + " | Distance: " + str(turnDist) + " | Dial After: " + str(dialPos))

inFile.close()
#print(lineCount)
print("Count: " + str(zeroCount))
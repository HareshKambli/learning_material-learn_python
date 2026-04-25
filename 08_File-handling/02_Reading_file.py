
" read() " #entire file as one string
with open("sample.txt","r") as f:
    content = f.read()
    print(content)

#Output
# Hello, Harrya
# This is line 2
# This is line 3


" readline "    # reads one line at a time
with open("sample.txt","r")as f:
    line1 = f.readline()        
    line2 = f.readline()        
    print(line1)            # Hello, Harrya
    print(line2)            # This is line 2


# Python remembers where you are in the file via a cursor. 
# Each readline() advances the cursor.


"  readlines  "     # reads all lines as a list
with open("sample.txt", "r") as f:
    lines = f.readlines()
    print(lines)                # ['Hello, Harrya!\n', 'This is line 2.\n', 'This is line 3.\n']


# loop through them
for line in lines:
    print(line.strip())     # strip() removes the \n


# Best approach - Iterate direct on file
with open("sample.txt", "r") as f:
    for line in f:
        print(line.strip())

#This is best approach for large files as it doesnt load everything into memory at once


""" 
The cursor tracks where in the file you currently are 

tell()  -> Returns current cursor position
seek()  -> Move cursor to required position

"""

with open("sample.txt","r") as f:
    print(f.tell())    # 0 - at the start

    word = f.read(5)    # reads first 5 character
    print(f.tell())     # 5

    f.seek(0)           # cursor moved to 0 position back to start
    f.seek(10)          # cursor moved to 10th position




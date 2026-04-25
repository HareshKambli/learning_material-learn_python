"""
File handling lets your program read from file and write to file

Everything starts with open()

"""

# file = open(filename, mode)

file = open("sample.txt", "r")
content = file.read()
print(content)
file.close()


"""
File modes
----------------------------------------

"r"     read            Read existing file - error if not found
"w"     write           Create new or owerwrite existing file
"a"     append          Add to end of file - create new if file not found
"r+"    Read and write  allow read and write - file must exist
"rb"    Binary read     Read images, pdf, non-text files
"wb"    Binary write    Write binary files

"""


""" 
Using old way like earlier shown is too risky.
file.close()  statement is easy to forget
If dev miss to write that statement and program crashes then that file remail opens

Correct way - with statement

"""

with open("sample.txt","r") as f:
    content = f.read()


# file is automatically closed here even if exception occurs

" with uses __enter__ and __exit__ magic methods to  guarantee the file closes"


with open("sample.txt","w") as f:
    f.write("Hello\n")
    f.write("Haresh!!")







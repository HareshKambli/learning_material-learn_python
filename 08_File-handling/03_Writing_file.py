
"  write  "  
with open("sample.txt", "w") as f:
    f.write("Hello, Harrya!\n")
    f.write("This is line 2.\n")
    f.write("This is line 3.\n")

# sample.txt now contains:
# Hello, Harrya!
# This is line 2.
# This is line 3.

" Mode 'w' overwrites the entire file if already exists. All the previous content is gone "


"  writeline "   # write a list of strings
lines = [
    "Python is amazing.\n",
    "File handling is useful.\n",
    "Learning every day.\n"
]

with open("notes.txt", "w") as f:
    f.writelines(lines)

#------------------------------------------------------------------------------------

"  Append "   #add without overwriting
with open("notes.txt", "a") as f:
    f.write("This line is appended.\n")
    f.write("So is this one.\n")

# previous content stays, new lines added at bottom
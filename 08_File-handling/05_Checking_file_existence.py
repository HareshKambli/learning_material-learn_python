import os

# check if file exists
print(os.path.exists("sample.txt"))

# check if it is a file not a folder
print(os.path.isfile("sample.txt"))

# Check if it's a folder
print(os.path.isdir("sample.txt"))       # False

# Get file size in bytes
print(os.path.getsize("sample.txt"))     # e.g. 47

# Get filename and extension
print(os.path.splitext("sample.txt"))
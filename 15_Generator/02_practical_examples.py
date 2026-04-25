# Even numbers

def even_numbers(range):
    num = 0
    while num<=range:
        yield num
        num+=2


for num in even_numbers(10):
    print(num)



# Fibonnaci numbers
def fibonacci(range):
    a,b = 0,1
    count = 0
    while count < range:
        yield a
        a,b=b,a+b
        count+=1


for num in fibonacci(8):
    print(num)



# read large file one by one
def read_large_file(filename):
    with open(filename, "r") as f:
        for line in f:
            yield line.strip()


for line in read_large_file("data.txt"):
    print(line)
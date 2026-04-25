
"""
    Lambda function

Lambda function can take any number of arguments but can have
only one expression

lambda arguments:expression

"""

x = lambda a,b:a*b
print(x(10,20))

result = lambda x,y,z : x*y*z
result(10,20,30)


"write a program to checck if number in the given list is odd"
lst = [2,4,7,9,6,8,3]
for i in lst:
    result = lambda i:i%2==1
    print(result(i))


max_value = lambda x,y: x if x>y else y
min_value = lambda x,y: x if x<y else y
max_value(10,20)
min_value(10,20)
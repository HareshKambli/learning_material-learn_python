"""
List compherensions = writing list operations in single line instead of using for loop

Syntax:
    [expression for value in iterable if condition]
"""


#Program to double all the values of list
#normal way
doubles = []
for i in range(1,11):
    doubles.append(i*2)

print(doubles)


# using list comrehension
doubles = [i*2 for i in range(1,11)]


# identify even numbers from list
numbers = [1,3,5,6,9,7,8,4,0,2]
even_numbers = [i for i in numbers if i%2==0]


# identify students name start with "A" and make it uppercase
students = ["akash","abhishek","haresh","shweta","anish"]
result = [student.upper() for student in students if student.startswith("a")]


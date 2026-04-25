"""
        Filter function

    returns all elements that pass condition

    filter(function, collections)
"""

# check if grade>=60 select those grades only
grades = [91, 32, 83, 44, 75, 56, 67]

def is_passing(grade):
    return grade>=60

passing_grades = filter(is_passing,grades)
print(list(passing_grades))



# lambda-map-filter
passing_grades = filter(lambda grade: True if grade>=60 else False, grades)
print(list(passing_grades))
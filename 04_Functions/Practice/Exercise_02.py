
"""  
Create two functions, one to elevate a number to square and the second to elevate to cube. 
Run both functions to the elements at the same time.  

"""

listOfNumbers = [0,1,2,3,4,5,6,7]


square_result = list(map(lambda x : x**2, listOfNumbers))
cube_result = list(map(lambda x:x**3, listOfNumbers))


for i in range(0,len(square_result)):
    result = [square_result[i],cube_result[i] ]
    print(result)
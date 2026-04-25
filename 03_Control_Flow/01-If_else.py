"""
if-else block
"""
age = 18
if age>18:
    print("Eligible to drive")
elif age==18:
    print("Apply for license")
else:
    print("Not eligible to drive")


" You can use and, or, not "

age = 19
license = True
if age>18:
    if license:
        print("Eligible to drive")
    else:
        print("Apply for license")
elif age==18 and license==False:
    print("Apply for license")
elif age==18 or license == True:
    print("Eligible")
else:
    print("Not eligible to drive")



" short hand if "
if age>=18 : print("adult")


"--- short hand if else ---"
print("adult") if age>=18 else print("not adult")


    
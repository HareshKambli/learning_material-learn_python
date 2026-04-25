
day = 4

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case _:
        print("Weekend")    


# If no match then execute case _ 
# _ block should always be last

" combine using | "

day = 4

match day:
    case 1 | 2 | 3 | 4 :
        print("weekday")
    case 5 | 6 | 7:
        print("weekend")


" If statements as guard"
month = 5
day = 4
match day:
    case 1 | 2 | 3 | 4 if month == 5:
        print("weekday in may")
    case 1 | 2 | 3 | 4 if month == 4:
        print("weekday in april")
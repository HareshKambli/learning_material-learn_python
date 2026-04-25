import csv

def find_by_city(city):
    city_employee = []

    with open("./employee.csv","r") as f:
        reader = csv.DictReader(f)

        for row in reader:
            if row["city"].lower() == city.lower():
                city_employee.append(row)

    return city_employee

print(find_by_city("Mumbai"))


def highest_paid_employee():
    with open("./employee.csv","r") as f:
        reader = csv.DictReader(f)
        employee = list(reader)
       
        max_salary = max(int(row["salary"]) for row in employee)


        for row in employee:
            if int(row["salary"]) == max_salary:
                return row
            

print(highest_paid_employee())


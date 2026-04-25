

names = ["Harrya", "Rahul", "Priya"]
it = iter(names)

print(next(it))
print(next(it))             # Rahul
print(next(it, "No more"))  # Priya   ← "No more" is default value
print(next(it, "No more"))  # No more ← instead of StopIteration

# next(iterator, default) — second argument is returned instead of raising StopIteration.


# zip() — iterate two iterables together
names   = ["Harrya", "Rahul", "Priya"]
salaries = [70000, 85000, 120000]

for name, salary in zip(names, salaries):
    print(f"{name} takes {salary}")



# enumurate()  - iterate with index
skills = ["Python", "QA", "ML", "SQL"]

for index, skill in enumerate(skills):      # will start index from 0
    print(f"{index} -> {skill}")

for index, skill in enumerate(skills, start=1):      # will start index from 1
    print(f"{index} -> {skill}")
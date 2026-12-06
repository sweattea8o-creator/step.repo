class Student:
    print("Hi")

    def __init__(self, height=165, age=13):
        self.height = height
        self.age = age


banu = Student(height=172, age=15)
zeynab = Student()

print(banu.height)
print(zeynab.height)
print(banu.age)
print(zeynab.age)
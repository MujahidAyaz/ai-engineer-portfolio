class Car:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def show_info(self):
        print(f"Brand: {self.brand}, Speed: {self.speed}")

car1 = Car("Toyota", 120)
car2 = Car("Ford", 140)

car1.show_info()
car2.show_info()

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def result(self):
        return "Pass" if self.marks > 50 else "Fail"

student1 = Student("Alice", 75)
print(student1.result())

# class Student:
#     def __init__(self):
#         self.name = "Tayani"
#         self.age = 20

# s = Student()

# print(s.name)
# print(s.age)


class student:
    def __init__(self):
        self.name ="tayani"
        self.__age = 20
    def edit(self,age):
        self.__age = age
    def show(self):
        print(self.__age)

s = student()
s.edit(77)
s.show()
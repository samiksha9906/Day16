
class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self,name):
        self.name=name
        print(f" name of Dog is {self.name} barks")

class Cat(Animal):
    def sound(self,name):
        self.name=name
        print(f" name of Cat is {self.name} meows")

# Create objects of each class
animal = Animal()
dog = Dog()
cat = Cat()

# Call the sound method for each object
animal.sound()
dog.sound("sheru")
cat.sound("rita")
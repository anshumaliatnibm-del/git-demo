class Animal:
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        return "Bark"

class Cat(Animal):
    def sound(self):
        return "Meow"

def make_sound(animal):
    print(animal.sound())

# create instance

dog = Dog()
cat = Cat()

# same function pass class name
make_sound(dog)
make_sound(cat)

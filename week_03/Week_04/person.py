
#  class supperclass
class Person:
    def __init__(self, name, address, age):

        self.__name = name
        self.address = address
        self.age = age

    def describe(self):
        return "Person({}, {})".format(self.__name, self.age)

    def greet(self):
        #print("Greetings from the person " + self.__name)
        #print(" Hi, " + self.name)
        print("Hi, " + self.name)

    @property 
    #def get_name():
    def name():
        self.__name = value
        return self.__name
    

    @name.setter
    def name(self, value):
            if value == "":
                raise Exception(f" Your name can't be empty.")
            else:
                self.__name = value
        #self.__name = value   


person1 = Person("Alice", "123 Main St", 30)
#print(person1.describe())
person1.greet()
person1.name = "Christine"
person1.greet()
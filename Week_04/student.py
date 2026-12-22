from person import Person

class Student(Person):
    def __init__(self, name, address, age, student_id):
    
        super().__init__(name, address, age)
        # self.name = name
        # self.address = address
        # self.age = age
        # self.student_id = student_id
        # self.courses = []
        self.student_id = student_id

# additional method
    def enrol_in_course(self, course_code):
        self.courses.append(course_code)

# def greet(self):

#         print("Greetings from the student " + self.__name)

def greet(self):

        # print("Greetings from the student " + self.get_name())
        # using the property
        #print("Greetings from the student " + self.get_name)
        print("Greetings from the student " + self.name)
        
#if __name__ == __main__   

student1 = Student("Alice", "123 Main St", 20, "S12345")
student1.greet()

# student1 = Student("Kenneth Brannagh", "London", 18, 57)
# student1.greet()
# student1.name = "Isabel"
# student1.greet()

student1 = Student("Alice", "123 Main St", 20, "S12345")
student1.name = ""
print(student1.name)

# Use input() to collect information from the user 
# create a simple interactive menu using if/elif conditions and a loop.
# Implement add, update, delete and search for students.

from db_config import create_student_table
from db_main import add_student, view_student, search_student, update_student,delete_student,search_student_id

def menu():
   
    print(f"                 **************************"+
          "\n                 Student Management System \n                 **************************"+"\n")
    print(f"                 1. Add new student")
    print(f"                 2. View all student")
    print(f"                 3. Search student by Name")
    print(f"                 4. Update student by ID")
    print(f"                 5. Delete student by ID")
    print(f"                 6. Exit")

def main():
    create_student_table()
    while True:
        menu()
        choice = input(f"           Select an option (1-5): ")
        if choice == '1':
            name = input(f"     Enter student name    : ")
            address = input(f"      Enter student address : ")
            age = int(input(f"      Enter student age : "))
            # basic validation
            # search name is alredy added
            student = search_student(name)
            record_count = len(student)
            if record_count > 0:
                print(f"        Student record already entered.")
            else:   
                add_student(name, address,age)
            
        elif choice == '2':
            student = view_student()
            record_count = len(student)
            if record_count == 0:
                            print(f"        No Student records found.")
            else:  
                for st_data in student:
                    print(f"         Student Data  "+"\n"+"      ---------------"+"\n",st_data)
        elif choice == '3':
            name = input("Enter name to search: ")

            student = search_student(name)
            record_count = len(student)
            if record_count == 0:
                print(f" student",name, 'record not found.')
            else:  
                for st_data in student:
                    print(f"         Student Data  "+"\n"+"      ---------------"+"\n",st_data)

        elif choice == '4':  # update
            student_id = int(input("Enter user ID to Update: "))
             # basic validation
            # search ID is alredy added
            student = search_student_id(student_id)
            record_count = len(student)

            if record_count == 0:
                    print(f"        Student ID not found for Update.")
            else:   
                address = input(f"      Enter new student address : ")
                age = int(input(f"      Enter new student age : "))
                update_student(student_id,address,age)
        elif choice == '5': # delete
            student_id = int(input("Enter student ID to delete: "))
            student = search_student_id(student_id)
            record_count = len(student)
            
            if record_count == 0:
             print(f"        Student ID not found for Delete.")
            else:  
              delete_student(student_id)
        elif choice == '5':
            print(" Exit sucessfully!")
            break
        else:
            print("Invalid choice, try again.")
            break
if __name__ == "__main__":
     main()

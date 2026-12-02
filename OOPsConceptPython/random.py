class Student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display(self):
        print("Name:", self.name)
        print("Roll Number:", self.roll_no)
        print("Marks:", self.marks,"\n")


class StudentManagementSystem:
    def __init__(self):
        self.studentlist = []

    def add_student(self, name, roll_no, marks):
        student = Student(name, roll_no, marks)
        self.studentlist.append(student)
        return True

    def display_students(self):
        if not self.studentlist:
            print("No student record found")
            return

        for student in self.studentlist:
            student.display()

    def find_student(self,roll_no):
        for student in self.studentlist:
            
            if student.roll_no == roll_no:
                print("Student roll no of :",student.roll_no)
                return student

            elif student.roll_no != roll_no:
                ("there isnt student of roll no",student.roll_no)
        return None




def main():
    system = StudentManagementSystem()

    system.add_student("Amit",69,100)
    system.add_student("Omkar",55,99)
    student = system.find_student(55)
    student.display()


    # system.display_students()


if __name__ == "__main__":
    main()
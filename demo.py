class student:

    def __init__(self,name,grade,percentage):
        self.name = name
        self.grade = grade
        self.__percentage = percentage

    def student_details(self):
        print(f'Student named {self.name} is in class {self.grade} and having {self.percentage} percantage.')

    def get_percentage(self):
        return self.__percentage

student1 = student("Sid",12,89)
student2 = student("Chotu",12,0)
# student1.student_details()
# student2.student_details()
print(student1.get_percentage())
# print(student1.__dict__)
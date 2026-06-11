class StudentDatabase:
    student_list=[]
    @classmethod
    def add_student(self,student):
        self.student_list.append(student)
class Student:
    def __init__(self,student_id,name,depertment,is_enrolled):
        self.student_id=student_id
        self.name=name
        self.depertment=depertment
        self.is_enrolled=is_enrolled
        StudentDatabase.add_student(self)
    
    def enroll_student(self):
        if self.is_enrolled:
            raise Exception("Student has already enrolled")
        self.is_enrolled=True
        print("Student Enrolled successfully")
    def drop_student(self):
        if not self.is_enrolled:
            raise Exception("Student hasn\'t enrolled yet")
        self.is_enrolled=False
        print("Student dropped successfully")
    def view_student_info(self):
        if self.is_enrolled is True:
            status='Enrolled'
        else:
            status='Not enrolled'
        print(f'Student ID : {self.student_id}')
        print(f'Name       : {self.name}')
        print(f'Depertment : {self.depertment}  ')
        print(f'Status     : {status}')
        print('_'*30)
s1=Student(101,'Rahib','ICE',True)
s2=Student(102,'Rohan','Power',False)
s3=Student(103,'Polok','EEE',True)
while True:
    print('***Which Option would you like to choose***')
    print('1.View all Students')
    print('2.Enroll Student')
    print('3.Drop Student')
    print('4.Exit')
    choose=input('Which Number Would You Like:')
    if choose =='1':
        for student in StudentDatabase.student_list:
            student.view_student_info()
            
    elif choose =='2':
        id=int(input('Give the student Id'))
        found = False
        for student in StudentDatabase.student_list:
            if student.student_id==id:
                found = True
                try:
                    student.enroll_student()
                except Exception as e:
                    print(e)
        if not found:
            print('Invalid Id')
        print('-'*10)
    elif choose =='3':
        id=int(input('Give the student Id'))
        found = False
        for student in StudentDatabase.student_list:
            if student.student_id==id:
                found = True
                try:
                    student.drop_student()
                except Exception as e:
                    print(e)
        if not found:
            print('Invalid Id')
        print('-'*10)
    elif choose == '4':
        print('Thank You.')
        break
    else:
        print('Choose anything from 1 to 4')
    

            
             


        
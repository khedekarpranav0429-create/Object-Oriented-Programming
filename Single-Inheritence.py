def Main():
    print()
    Lenght=int(input("Enter Number of Records: "))
    Student=[]
    
    for Data in range (Lenght):
       print("Enter Details of ",Data+1," Student")
       Roll_Number=int(input("Enter the Roll No :"))
       Name=input("Enter Name Of The Student: ")
       marks=int(input("Enter The marks: "))
       obj=Display(Roll_Number,Name,marks)
       Student.append(obj)
    
    print("Record Stored Succesfully ")
    print()
    choice=input("Do You want to displat Record[yes/no]:")
    if choice.lower()=='yes':
        for i in Student:
            i.show()
    else:
        print("Program Enden ")
class Student :
    def __init__(self,Roll_Number,Name,Marks):
        self.Roll_Number=Roll_Number
        self.Name=Name
        self.Marks=Marks  
class Display(Student):
    def show(self):
        print("--------------------")
        print("Roll No :", self.Roll_Number)
        print("Name    :", self.Name)
        print("Marks   :", self.Marks)

Main()
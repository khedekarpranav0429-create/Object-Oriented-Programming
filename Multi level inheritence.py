class Student_Data:
    def __init__(self,StudentID,Name,Python,SoftwareDevelopment,Maths):
        self.Name=Name
        self.StudentID=StudentID
        self.Python=Python
        self.SoftwareDevelopment=SoftwareDevelopment
        self.Maths=Maths
class Statistics(Student_Data):
    def Calculation(self):
        self.Total=self.Python + self.SoftwareDevelopment + self.Maths
        self.Percent=self.Total /300 *100
        self.Average=self.Total/3
        
        if self.Percent >= 85:
            self.Grade='A'
        elif  self.Percent >= 70:
            self.Grade='B'
        elif self.Percent >= 45:
            self.Grade='C'
        else:
            self.Grade='Fail'
class Result(Statistics):
    def ShowResult(self):
        self.Calculation()
        print("------------------------")
        print("Roll No: ",self.StudentID)
        print("Student Name: ",self.Name)
        print("Total Marks: ", self.Total)
        print("Average :",self.Average)
        print("Grade: ",self.Grade)
        print("Percentage: ",self.Percent)

obj=Result(1001,'Pranav',89,76,90)
obj.ShowResult()
obj1=Result(1002,'Rajiv',59,96,70)
obj1.ShowResult()


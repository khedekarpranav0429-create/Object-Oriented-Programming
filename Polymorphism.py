class SchoolDetails:
    def __init__(self,Id,Name,Marks):
        self.StudenID=Id
        self.Name=Name
        self.Marks=Marks
    def Display(self):
        print()
        print("Student Id:",self.StudenID)
        print("Student Name: ",self.Name)
        print("Marks: ",self.Marks)
class College:
    def __init__(self,Id,Name,Marks):
            self.StudenID=Id
            self.Name=Name
            self.Marks=Marks
    def Display(self):
            print()
            print("Student Id:",self.StudenID)
            print("Student Name: ",self.Name)
            print("Marks: ",self.Marks)
def Showdetails(obj):
     obj.Display()
Showdetails(SchoolDetails(10001,'Pranav',340))
Showdetails(College(10003,'Rohit',300))

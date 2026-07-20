class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    
        print("\nName:",self.name,"\n","Salary: ",self.salary)

a=Employee('Pranav',100)
b=Employee('Rohan',10000)
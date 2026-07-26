class Employee:
    def __init__(self,Name,Id,Salary,Department):
        self.Name=Name
        self.EmployeeID=Id
        self.__Salary=Salary
        self.Department=Department
        self._Number=178
    def Display(self):
        print("Employee Name:",self.Name)
        print("Employee Id: ",self.EmployeeID)
        print("Employee Salary: ", self.__Salary)
        print("Department: ",self.Department)

obj=Employee('Pranav',10023,49000,'Information Technoloy')
print(obj.Name)
print(obj.Department)
print(obj.EmployeeID)
print(obj._Number) # Protected
#print(obj.__Salary)  So Here the statement will no run and give me an error because salary is private 
print()
obj.Display()


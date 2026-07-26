from abc import ABC , abstractmethod
class  Vehicle(ABC):
    @abstractmethod
    def VehicleDetails(self):
        pass
    def Show():
        pass
class Maruti(Vehicle):
    def VehicleDetails(self):
        self.Name='Maruti'
        self.Numberplate='MH085678'
        self.color='Blue'
        self.Type='4 Wheeler'
        print("Vehicle Name : ",self.Name)
        print("Vehile Number: ",self.Numberplate)
        print("Color: ",self.color)
        print("Type: ",self.Type)


    def Show(self):
       print("The Information of Vehicle Given Below")

obj=Maruti()
obj.Show()
obj.VehicleDetails()
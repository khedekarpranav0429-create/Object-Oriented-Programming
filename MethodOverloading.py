#Python has no direct technique like C++ where you can create multiple methods with the same name and different parameters.
class Shape:
    def Calculate(self,value,value1=None):
        if value1 is None:
            self.Square= value * value
            print("Area Of Square :", self.Square)
        else:
            self.Rectangle=value1 * value
            print("Area Of Rectangle :", self.Rectangle)
object=Shape()
object.Calculate(9)
object.Calculate(10,6)

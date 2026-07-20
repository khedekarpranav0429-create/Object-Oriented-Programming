class Factorial:
    def __init__(self,num):
        self.num=num
        fact=1
        
        while self.num>1:
            fact=fact*self.num
            self.num=self.num-1
        print(fact)

object2=Factorial(7)
object3=Factorial(9)
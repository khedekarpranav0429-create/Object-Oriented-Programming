import ADD as a
import subtract as s
class Calculatore:
    def __init__(self,Number1,Number2):
        self.Number1=Number1
        self.Number2=Number2
        a.Add(self.Number1,self.Number2)
        s.Subtract(self.Number1,self.Number2)
obj=Calculatore(90,70)
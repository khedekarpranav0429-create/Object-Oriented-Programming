class Initialization:
    def __init__(self):
        self.Number1 = int(input("Enter the 1st Number: "))
        self.Number2 = int(input("Enter the 2nd Number: "))


class Message:
    def __init__(self):
        self.string = "This is a demo of how multiple inheritance works."


class Display(Initialization, Message):
    def __init__(self):
        Initialization.__init__(self)
        Message.__init__(self)

    def Show(self):
        Addition = self.Number1 + self.Number2
        print("Addition:", Addition)
        print(self.string)


obj = Display()
obj.Show()
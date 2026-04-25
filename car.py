class Car:

    def __init__(self,model,year,colour):
        self.model = model
        self.colour = colour
        self.year = year

    def  drive(self):
        print(f"the car driving  {self.year}")



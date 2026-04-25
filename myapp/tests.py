class Animal:
    
    def __init__(self,name,type):
        
        self.name = name
        self.type = type
        
    def __str__(self):
        return f'{self.name} and {self.type}'
        
    
    def showAnimal(self):
        print(f'animal name is {self.name} and animal type is {self.type}')
        
    def info(self):
        print('this is animal parent class')
        
        
    


class Dog(Animal):
    
    def __init__(self,breed):
        self.breed = breed
        
    def showDog(self):
        print(f'dog breed is {self.breed}')
        
    
dog1 = Dog('shephard')
dog1.showDog()
dog1.info()

animal = Animal('dog','pet')
print(animal)

data = {'one':'1','two':'2','three':'3','four':'4','five':'5'}
for item in data:
    print(item)


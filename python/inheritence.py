class animal:
    def __init__(self, name):
        self.name = name
        
    def move(self):
        print(f"{self.name} is moving")
        
class Cat(animal):
    
    def meow(self):
        print(f"{self.name} is saying meow meow!")
        
cat1= Cat("Ayko")
cat1.move()    
cat1.meow()    

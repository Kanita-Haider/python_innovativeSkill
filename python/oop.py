class Cat:
    def __init__(self, name, color):
        self.name = name
        self.color = color
        
    def describe(self):
        print(f"Cat's name is {self.name} and color is {self.color}")
    
cat1 = Cat("ayko", "brown")
cat1.describe()



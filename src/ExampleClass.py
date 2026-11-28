class Dog: 
    wheel = 2 #staticdir, bütün class için aynıdır özel obje üzerinde değişimden dolayı ortaya çıkabilir.
    def __init__(self, name :str, age :int, breed :str):
        self.name = name
        self._age = age # özel attribute, sadece class içi erişilmelidir
        self.breed = breed


    def bark(self):
        return f"{self.name} says woof"
        
        

BuyukKopekl = Dog("Koru", 2, "Kangal")

print(BuyukKopekl.bark())
print(BuyukKopekl.wheel)

print(BuyukKopekl._age) # özel attribute, sadece class içi erişilmelidir



BuyukKopekl.wheel = 5
print(BuyukKopekl.wheel)
print(Dog.wheel)

class SmallDog(Dog): #İnheritance, büyük köpek sınıfından getirilmiştir
    def __init__(self, name :str, age :int, breed :str, size :str):
        super().__init__(name, age, breed)
        self.size = size
    
    #Overriding
    def bark(self):
        return f"{self.name} says yip"






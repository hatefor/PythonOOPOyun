from abc import ABC, abstractmethod

class hayvan(ABC):

    @abstractmethod
    def ses_cikar(self): ...
        


class Dog: 
    wheel = 2 #staticdir, bütün class için aynıdır özel obje üzerinde değişimden dolayı ortaya çıkabilir.
    def __init__(self, name :str, age :int, breed :str):
        self.name = name
        self._age = age # özel attribute, sadece class içi erişilmelidir
        self.breed = breed

    @property
    def age(self):
        return self._age
    @staticmethod
    def get_wheel():
        return Dog.wheel


    def bark(self):
        return f"{self.name} says woof"


class SmallDog(Dog, hayvan): #Inheritance, büyük köpek sınıfından getirilmiştir
    def __init__(self, name :str, age :int, breed :str, size :str):
        super().__init__(name, age, breed)
        self.size = size

    def ses_cikar(self):
        return f"{self.name} says yip"
    
    #Overriding
    def bark(self):
        return f"{self.name} says yip"




#Modüller için var sadece çalıştırıldığında çalışır, import edildiğinde çalışmaz.

BuyukKopekl = Dog("Koru", 2, "Kangal")

print(BuyukKopekl.bark())
print(BuyukKopekl.wheel)

print(BuyukKopekl._age) # özel attribute, sadece class içi erişilmelidir

BuyukKopekl.wheel = 5
print(BuyukKopekl.wheel)
print(Dog.wheel)

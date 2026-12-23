class Dog:
    name=None
    breed=None
    height=None
    weight=None
    race=None

#PC - Parameterized Constructor

    def __init__(self,nameGiven, breedGiven):
        print("PC")
        self.name = nameGiven
        self.breed = breedGiven

    def bark(self):
        print("Brking! -> ", self.name)

    def talk(self):
        print("talking")


chow = Dog("chow", "mastiff")
chow.bark()

desi = Dog("rancho", "desi")
desi.bark()


class Person:
    #Attrbutes
    name = None
    id = None
    age = None
    height = None
    gender = None
    phone_no = None
    address = None
    email = None

    #Behavior
    def talk(self):
        print("Hello talk")

    def eat(self):
            print("Hello eat")

    def doCodingQueston(self):
        print("Hello doCodingQueston")

    
pra_obj_ref = Person()
    # Person() creates an object. amit_obj_ref refers to it.
pra_obj_ref.talk()
pra_obj_ref.eat()
pra_obj_ref.doCodingQueston()

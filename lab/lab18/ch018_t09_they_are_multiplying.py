class Animal(object):
    is_alive = True
    health = "good"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def description(self):
        print(self.name)
        print(self.age)


hippo = Animal("Peter", 10)
sloth = Animal("Steve", 7)
ocelot = Animal("Sarah", 3)
print(hippo.health)
print(sloth.health)
print(ocelot.health)

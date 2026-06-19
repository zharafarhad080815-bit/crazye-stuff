#Write a program to create a cat class with one class variable and two instance variables, and display the details of cat of two different breeds.
class Cat:
    species = "Mammal"

    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

cat1 = Cat("Fluffy", "Persian")
cat2 = Cat("Whiskers", "Siamese")

print("Species:", Cat.species)
print("Name:", cat1.name, "Breed:", cat1.breed)
print("Name:", cat2.name, "Breed:", cat2.breed)
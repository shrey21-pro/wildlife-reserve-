from abc import ABC, abstractmethod


class Animal(ABC):

    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.__health_level = 100

    @property
    def health_level(self):
        return self.__health_level

    @health_level.setter
    def health_level(self, value):
        if not isinstance(value, (int, float)):
            raise TypeError("Health must be a number.")
        if value < 0 or value > 100:
            raise ValueError(f"Health must be between 0 and 100 (got {value}).")
        self.__health_level = value

    def status(self):
        if self.__health_level >= 70:
            return "healthy"
        elif self.__health_level >= 30:
            return "needs attention"
        return "critical - call the vet!"

    @abstractmethod
    def make_sound(self):
        pass

    @abstractmethod
    def eat(self):
        pass

    def __str__(self):
        return f"{self.__class__.__name__} '{self.name}' (age {self.age}, health {self.__health_level}%)"


class Lion(Animal):
    def __init__(self, name, age, mane_size):
        super().__init__(name, age)
        self.mane_size = mane_size

    def make_sound(self):
        return f"{self.name} the lion ROARS loudly! (mane size: {self.mane_size} cm)"

    def eat(self):
        return f"{self.name} tears into 5 kg of fresh meat."


class Elephant(Animal):
    def __init__(self, name, age, tusk_length):
        super().__init__(name, age)
        self.tusk_length = tusk_length

    def make_sound(self):
        return f"{self.name} the elephant TRUMPETS! (tusks: {self.tusk_length} cm)"

    def eat(self):
        return f"{self.name} munches 150 kg of grass, leaves and bark."


class Parrot(Animal):
    def __init__(self, name, age, vocabulary):
        super().__init__(name, age)
        self.vocabulary = vocabulary

    def make_sound(self):
        return f"{self.name} the parrot squawks: '{self.vocabulary[0]}!'"

    def eat(self):
        return f"{self.name} cracks open seeds and nibbles on fruit."


class Keeper:
    def __init__(self, name):
        self.name = name

    def feed_all(self, animals):
        print(f"Keeper {self.name} starts the feeding round:")
        for animal in animals:
            print(f"   -> {animal.eat()}")


def daily_routine(animals_list):
    print("\n=== DAILY ROUTINE ===")
    for animal in animals_list:
        print(f"[{animal.__class__.__name__}]")
        print("   Sound:", animal.make_sound())
        print("   Meal :", animal.eat())


STUDENT_NAME = "SHRIYANSH ANIL GULAVE"
ROLL_NO = "2126UDSM1083"


def main():
    print(f"Name   : {STUDENT_NAME}")
    print(f"Roll No: {ROLL_NO}\n")
    print("=== 1. ABSTRACTION: Animal cannot be created directly ===")
    try:
        Animal("Generic", 1)
    except TypeError as err:
        print("TypeError ->", err)

    print("\n=== 2. OBJECTS: creating three different animals ===")
    simba = Lion("Simba", 7, mane_size=45)
    dumbo = Elephant("Dumbo", 25, tusk_length=120)
    polly = Parrot("Polly", 3, vocabulary=["Hello", "Feed me", "Bye"])
    reserve = [simba, dumbo, polly]
    for animal in reserve:
        print(" ", animal)

    print("\n=== 3. ENCAPSULATION: health via getter and setter ===")
    print("Simba health (getter):", simba.health_level)
    simba.health_level = 55
    print("After setting 55     :", simba.health_level, "->", simba.status())
    simba.health_level = 20
    print("After setting 20     :", simba.health_level, "->", simba.status())

    for bad in (150, -10, "high"):
        try:
            dumbo.health_level = bad
        except (ValueError, TypeError) as err:
            print(f"Rejected {bad!r:7} -> {type(err).__name__}: {err}")

    print("\nTrying to read the private attribute directly:")
    try:
        print(simba.__health_level)
    except AttributeError as err:
        print("AttributeError ->", err)

    print("\n=== 4. POLYMORPHISM: same call, different behaviour ===")
    daily_routine(reserve)

    print("\n=== 5. STAFF ===")
    Keeper("Ravi").feed_all(reserve)

    print("\n=== 6. FINAL HEALTH REPORT ===")
    for animal in reserve:
        print(f"  {animal.name:<6} {animal.health_level:>3}%  {animal.status()}")


if __name__ == "__main__":
    main()

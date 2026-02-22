class Tvaryna:
    def __init__(self, name, age, species):
        self.name = name
        self.age = age
        self.species = species

    def speak(self):
        print("Тварина видає звук.")

    def info(self):
        print(f"Ім'я: {self.name}, Вік: {self.age}, Вид: {self.species}")


class Sobaka(Tvaryna):
    def __init__(self, name, age, breed):
        super().__init__(name, age, "Собака")
        self.breed = breed
    def speak(self):
        print("Гав-гав!")

    def fetch(self):
        print(f"{self.name} приносить м'ячик.")


class Kit(Tvaryna):
    def __init__(self, name, age, color):
        super().__init__(name, age, "Кіт")
        self.color = color

    def speak(self):
        print("Мяу!")

    def scratch(self):
        print(f"{self.name} дряпає меблі.")


if __name__ == "__main__":
    dog = Sobaka("Бобік", 3, "Лабрадор")
    cat = Kit("Мурчик", 2, "Сірий")

    dog.info()
    dog.speak()
    dog.fetch()

    print()

    cat.info()
    cat.speak()
    cat.scratch()
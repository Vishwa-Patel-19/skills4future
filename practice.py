class Person:
    def __init__(self, name, age):
        self._name = name # Protected attribute
        self._age = age
    def get_name(self):
        return self._name
person = Person("Alice", 30)
print(person.get_name()) # Accessing protected attribute through method
print(person._name) # Accessing protected attribute directly (not recommended)
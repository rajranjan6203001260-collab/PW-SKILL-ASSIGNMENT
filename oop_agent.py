class OOPAgent:
    def __init__(self):
        self.theory_questions = {
            1: {
                "question": "What is object oriented programming language oops?",
                "answer": "Object-Oriented Programming (OOP) is a programming paradigm based on the concept of \"objects,\" which can contain data (attributes or properties) and code (methods or functions) that operate on that data. The core idea is to model real-world entities as objects within the program, promoting modularity, reusability, and maintainability of code."
            },
            2: {
                "question": "What is a class in opp?",
                "answer": "A class in Object-Oriented Programming (OOP) is a blueprint or a template for creating objects. It defines a set of attributes (data) and methods (functions) that the objects created from this class will possess. Think of it like a cookie cutter: the class is the cookie cutter, and the cookies you make with it are the objects."
            },
            3: {
                "question": "What is an object in opp?",
                "answer": "Object-Oriented Programming (OOP), an object is a fundamental concept representing a real-world entity or a conceptual entity within a program. It is an instance of a class, which acts as a blueprint or template for creating objects."
            },
            4: {
                "question": "What is the difference between abstraction and encapsulation?",
                "answer": "Abstraction focuses on showing only the essential features of an object while hiding the complex implementation details. It defines what an object does without specifying how it does it, often achieved through abstract classes and interfaces.\n\nEncapsulation on the other hand, focuses on bundling data with the methods that operate on that data within a single unit (like a class) and restricting direct access to the internal state of an object. It ensures data integrity and controlled access through methods like getters and setters, essentially acting as a protective shield for the data."
            },
            5: {
                "question": "What are dunder methods in python?",
                "answer": "Dunder methods, also known as magic methods, are special methods in Python that are identified by their names starting and ending with double underscores (e.g., _init, __str, __add_). These methods are not meant to be called directly by the programmer but are invoked automatically by Python in response to certain operations or events."
            },
            6: {
                "question": "Explain the concept inheritance in opp?",
                "answer": "Inheritance in Object-Oriented Programming (OOP) is a fundamental concept that allows a new class (subclass or derived class) to inherit properties and behaviors (methods) from an existing class (superclass or base class). This promotes code reusability and establishes a \"is-a\" relationship between classes."
            },
            7: {
                "question": "What is polymorphism in opp?",
                "answer": "Polymorphism, in the context of Object-Oriented Programming (OOP), literally means \"many forms.\" It is a principle that allows objects of different classes to be treated as objects of a common type. This means that a single interface can represent multiple underlying forms of data or behavior."
            },
            8: {
                "question": "How is encapsulation achived in python?",
                "answer": "In Python, encapsulation is achieved primarily through conventions and the use of access modifiers (though not strictly enforced like in some other languages)."
            },
            9: {
                "question": "What is a constructer in python?",
                "answer": "In Python, a constructor is a special method used to initialize new objects of a class. It's automatically called whenever a new instance (object) of a class is created.\nThe most common constructor method in Python is _init_."
            },
            10: {
                "question": "What are class and static methods in python?",
                "answer": "Class methods in Python are methods that are bound to the class itself, not to an instance of the class. They receive the class as the first argument, conventionally named cls, instead of an instance. They are typically used for operations that involve the class's state or for creating alternative constructors. You define them using the @classmethod decorator.\n\nStatic methods in Python are methods that belong to a class but do not operate on the class or its instances. They do not receive any special first argument (like self or cls). They are essentially regular functions that are logically grouped within a class, often because they relate to the class's functionality but don't require access to its data or methods. You define them using the @staticmethod decorator."
            },
            11: {
                "question": "What is method in overloading in python?",
                "answer": "Python method overloading refers to the concept of having multiple methods with the same name within a single class, but with different functionalities or parameters. However, Python does not natively support traditional method overloading like some other languages (e.g., Java or C++), where you can define multiple methods with the same name but different parameter lists."
            },
            12: {
                "question": "What is method overriding in oop?",
                "answer": "Method overriding in Object-Oriented Programming (OOP) is a feature that allows a subclass or child class to provide a specific implementation of a method that is already defined in its superclass or parent class. When a method in a child class has the same name, same parameters (or signature), and same return type as a method in its parent class, it is said to be overriding the parent class's method."
            },
            13: {
                "question": "What is a property decorater in python",
                "answer": "A property decorator in Python, denoted by @property, is a built-in decorator that allows you to define methods within a class that can be accessed like attributes, without needing to call them explicitly with parentheses. It provides a way to encapsulate the logic of getting, setting, or deleting an attribute, giving you more control over attribute access and validation."
            },
            14: {
                "question": "What is polymorphism important in oop?",
                "answer": "Polymorphism is a fundamental concept in Object-Oriented Programming (OOP) that allows objects of different classes to be treated as objects of a common type, promoting code reusability, flexibility, and extensibility"
            },
            15: {
                "question": "What is an abstract class in python?",
                "answer": "An abstract class in Python is a class that cannot be instantiated directly and serves as a blueprint for other classes. It's designed to define a common interface and ensure that subclasses adhere to a specific structure and implement certain methods."
            },
            16: {
                "question": "What are advantage in oop?",
                "answer": "The advantages of Object-Oriented Programming (OOP) include modularity, reusability, inheritance, polymorphism, abstraction, encapsulation, easier maintenance and debugging, improved security, and enhanced productivity through real-world modeling and collaboration. These features enable developers to create more organized, scalable, flexible, and maintainable software by breaking down complex problems into smaller, self-contained objects."
            },
            17: {
                "question": "What is the difference between a class variable and an instance variable?",
                "answer": "The fundamental difference lies in their scope and how they are accessed and modified.\nClass Variables: These variables are shared by all instances (objects) of a class. They are defined directly within the class but outside any method. Changes to a class variable are reflected across all instances of that class. They are typically used for attributes common to all objects of a class, like a constant or a counter for the number of inst\ninstance Variables: These variables are unique to each instance of a class. They are defined within the methods of a class, typically in the _init_ method (constructor) using self.variable_name. Each instance gets its own copy of instance variables, and modifications to an instance variable in one object do not a…"
            },
            18: {
                "question": "What is multiple inheritance in python?",
                "answer": "Multiple inheritance is a feature in object-oriented programming where a class can inherit attributes and methods from more than one parent class. This allows a child class to combine functionalities from multiple sources."
            },
            19: {
                "question": "Explain the purpose of __str and __repr method in python.",
                "answer": "The _str_ and _repr_ methods in Python are special methods (also known as \\\"dunder\\\" methods) used to define how objects are represented as strings, serving different purposes:\n_str_ Method:\nPurpose: The _str_ method is designed to return a human-readable string representation of an object.\n_goal: Its primary goal is readability and providing a user-friendly description, often suitable for logging or displaying information to end-users.\n_repr_ Method:\nPurpose: The _repr_ method is intended to return a developer-friendly or unambiguous string representation of an object, primarily for debugging and development."
            },
            20: {
                "question": "What is the significance of the super() function in python?",
                "answer": "The super() function in Python is primarily used to access methods and properties of a parent or sibling class in an inheritance hierarchy.\nSignificance of super():\nCalling Parent Class Methods: It allows a subclass to call a method that is defined in its parent class, even if the subclass has overridden that method. This is crucial for extending or modifying parent class behavior without completely replacing it.\nMaintaining Method Resolution Order (MRO): In cases of multiple inheritance, super() correctly navigates the Method Resolution Order (MRO) to ensure that methods are called in the correct sequence, preventing unexpected behavior and ensuring proper initialization of all parent classes.\nInitialization in Inheritance: It's commonly used in the _init_ method of subclasses to call the _init_ method of the parent class, ensuring that the parent class's attributes are properly initialized before the subclass adds its own attributes.\nCode Reusability and Maintainability: By allowing subclasses to leverage parent class functionality, super() promotes code reusability and makes the inheritance structure more maintainable."
            },
            21: {
                "question": "What is the significance of the del method in python?",
                "answer": "The del method in Python, also known as the destructor, is significant because it allows for object finalization and resource cleanup when an object is about to be destroyed or garbage collected."
            },
            22: {
                "question": "What is the difference between @static method and @class methodin python?",
                "answer": "The main difference lies in how they access class and instance data and how they are bound to the class or an instance.\n\n@staticmethod:\nDecorates a method that belongs to the class but does not operate on instance-specific data or class-specific data.\nIt does not receive any implicit first argument (like self or cls).\nIt behaves like a regular function but is logically grouped within the class.\nIt cannot modify class state or instance state.\n\n@classmethod:\nDecorates a method that operates on class-specific data.\nIt receives the class itself as the first implicit argument, conventionally named cls.\nIt can access and modify class-level attributes.\nIt can be used to create alternative constructors for the class."
            },
            23: {
                "question": "How does poymorphism work in python with inheritance?",
                "answer": "Polymorphism, meaning \\\"many forms,\\\" in Python with inheritance allows objects of different classes to be treated as objects of a common superclass, enabling a single interface to be used for different data types or classes. This is primarily achieved through method overriding and method overloading (though Python doesn't support traditional method overloading in the same way as some other languages like Java)."
            },
            24: {
                "question": "What is method chaining in python oop?",
                "answer": "Method chaining in Python's Object-Oriented Programming (OOP) is a technique where multiple method calls are invoked sequentially on the same object in a single line of code. This is achieved by ensuring that each method, after performing its operation, returns a reference to the same object (often self), allowing another method to be called directly on the returned object."
            },
            25: {
                "question": "What is the pupose of the _ _call_ _ method in python?",
                "answer": "The purpose of the _call_ method in Python is to make instances of a class callable, meaning they can be treated and invoked like functions."
            }
        }

        self.practical_examples = {
            1: '''
class Animal:
  def spaek(self):
    print("Animal make sounds")
class Dog(Animal):
  def speak(self):
    print(" Barks")

# Test
dog = Dog()
dog.speak()
''',
            2: '''
from abc import ABC, abstractmethod
import math

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

# Test
print("Circle area:", Circle(5).area())
print("Rectangle area:", Rectangle(4, 6).area())
''',
            3: '''
class Vehicle:
    def __init__(self, type):
        self.type = type

class Car(Vehicle):
    def __init__(self, type, brand):
        super().__init__(type)
        self.brand = brand

class ElectricCar(Car):
    def __init__(self, type, brand, battery):
        super().__init__(type, brand)
        self.battery = battery

# Test
e_car = ElectricCar("Four-wheeler", "Tesla", "100 kWh")
print(e_car.type, e_car.brand, e_car.battery)
''',
            4: '''
class Bird:
    def fly(self):
        print("This bird can fly.")

class Sparrow(Bird):
    def fly(self):
        print("Sparrow flies high.")

class Penguin(Bird):
    def fly(self):
        print("Penguins cannot fly.")

# Test
for bird in [Sparrow(), Penguin()]:
    bird.fly()
''',
            5: '''
class BankAccount:
    def __init__(self, balance=0):
        self.__balance = balance  # private attribute

    def deposit(self, amount):
        self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient funds.")

    def check_balance(self):
        return self.__balance

# Test
acc = BankAccount(1000)
acc.deposit(500)
acc.withdraw(200)
print("Balance:", acc.check_balance())
''',
            6: '''
class Instrument:
    def play(self):
        print("Playing an instrument.")

class Guitar(Instrument):
    def play(self):
        print("Strumming the guitar.")

class Piano(Instrument):
    def play(self):
        print("Playing the piano.")

for inst in [Guitar(), Piano()]:
 inst.play()
''',
            7: '''
class MathOperations:
    @classmethod
    def add_numbers(cls, a, b):
        return a + b

    @staticmethod
    def subtract_numbers(a, b):
        return a - b

print(MathOperations.add_numbers(10, 5))
print(MathOperations.subtract_numbers(10, 5))
''',
            8: '''
class Person:
    count = 0

    def __init__(self, name):
        self.name = name
        Person.count += 1

    @classmethod
    def total_persons(cls):
        return cls.count

p1 = Person("Alice")
p2 = Person("Bob")
print("Total persons:", Person.total_persons())
''',
            9: '''
class Fraction:
    def __init__(self, numerator, denominator):
        self.numerator = numerator
        self.denominator = denominator

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

# Test
f = Fraction(3, 4)
print(f)
''',
            10: '''
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

# Test
v1 = Vector(2, 3)
v2 = Vector(4, 5)
print(v1 + v2)
''',
            11: '''
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")

p = Person("Raj", 20)
p.greet()
''',
            12: '''
class Student:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average_grade(self):
        return sum(self.grades) / len(self.grades)

s = Student("Arman", [80, 90, 70])
print("Average:", s.average_grade())
''',
            13: '''
class Rectangle:
    def __init__(self):
        self.length = 0
        self.width = 0

    def set_dimensions(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

# Test
rect = Rectangle()
rect.set_dimensions(5, 10)
print("Area of Rectangle:", rect.area())
''',
            14: '''
class Employee:
    def __init__(self, name, hours_worked, hourly_rate):
        self.name = name
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate

    def calculate_salary(self):
        return self.hours_worked * self.hourly_rate

class Manager(Employee):
    def __init__(self, name, hours_worked, hourly_rate, bonus):
        super().__init__(name, hours_worked, hourly_rate)
        self.bonus = bonus

    def calculate_salary(self):
        return super().calculate_salary() + self.bonus

# Test
emp = Employee("Alice", 40, 20)
mgr = Manager("Bob", 40, 30, 500)

print("Employee Salary:", emp.calculate_salary())
print("Manager Salary:", mgr.calculate_salary())
''',
            15: '''
class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity

p = Product("Laptop", 30000, 2)
print("Total Price:", p.total_price())
''',
            16: '''
from abc import ABC

class Animal(ABC):
    def sound(self):
        pass

class Cow(Animal):
    def sound(self):
        return "Moo"

class Sheep(Animal):
    def sound(self):
        return "Baa"

cow = Cow()
sheep = Sheep()
print("Cow sound:", cow.sound())
print("Sheep sound:", sheep.sound())
''',
            17: '''
class Book:
    def __init__(self, title, author, year_published):
        self.title = title
        self.author = author
        self.year_published = year_published

    def get_book_info(self):
        return f"'{self.title}' by {self.author}, published in {self.year_published}"

b = Book("Python Programming", "John Doe", 2021)
print(b.get_book_info())
''',
            18: '''
class House:
    def __init__(self, address, price):
        self.address = address
        self.price = price

    def house_info(self):
        return f"Address: {self.address}, Price: {self.price}"

class Mansion(House):
    def __init__(self, address, price, number_of_rooms):
        super().__init__(address, price)
        self.number_of_rooms = number_of_rooms

    def mansion_info(self):
        return f"{self.house_info()}, Rooms: {self.number_of_rooms}"

h = House("123 Street, Delhi", 5000000)
m = Mansion("456 Road, Mumbai", 15000000, 12)

print(h.house_info())
print(m.mansion_info())
'''
        }

    def answer_theory(self, num):
        if num in self.theory_questions:
            q = self.theory_questions[num]["question"]
            a = self.theory_questions[num]["answer"]
            return f"Question {num}: {q}\nAnswer: {a}"
        else:
            return "Question number not found."

    def run_practical(self, num):
        if num in self.practical_examples:
            code = self.practical_examples[num]
            try:
                exec(code)
                return "Practical example executed successfully."
            except Exception as e:
                return f"Error executing code: {e}"
        else:
            return "Practical example number not found."

    def start_interactive(self):
        print("Welcome to the OOP Agent!")
        while True:
            print("\nOptions:")
            print("1. Answer theory question (enter 'theory <num>')")
            print("2. Run practical example (enter 'practical <num>')")
            print("3. Quiz mode (enter 'quiz')")
            print("4. Exit (enter 'exit')")
            choice = input("Enter your choice: ").strip()
            if choice.startswith("theory "):
                try:
                    num = int(choice.split()[1])
                    print(self.answer_theory(num))
                except:
                    print("Invalid input.")
            elif choice.startswith("practical "):
                try:
                    num = int(choice.split()[1])
                    print(self.run_practical(num))
                except:
                    print("Invalid input.")
            elif choice == "quiz":
                self.quiz_mode()
            elif choice == "exit":
                break
            else:
                print("Invalid choice.")

    def quiz_mode(self):
        import random
        questions = list(self.theory_questions.keys())
        random.shuffle(questions)
        score = 0
        for q_num in questions[:5]:  # Quiz with 5 random questions
            q = self.theory_questions[q_num]["question"]
            a = self.theory_questions[q_num]["answer"]
            print(f"\nQuestion {q_num}: {q}")
            user_answer = input("Your answer (brief): ").strip()
            if user_answer.lower() in a.lower():
                print("Correct!")
                score += 1
            else:
                print(f"Wrong. Correct answer: {a}")
        print(f"\nQuiz over! Your score: {score}/5")

if __name__ == "__main__":
    agent = OOPAgent()
    agent.start_interactive()
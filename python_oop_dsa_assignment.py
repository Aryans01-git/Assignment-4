# Python + OOP + DSA Assignment

# --------------------------
# 1. Functions and Generators
# --------------------------

def greet_students():
    print("Hello, students! Welcome to class.")

# Difference between print and return:
# - print: outputs to console
# - return: sends value back to caller

# *args and **kwargs:
def print_args(*args):
    for arg in args:
        print(arg)

def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

# Iterator function:
class Counter:
    def __init__(self, start, end):
        self.current = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.current > self.end:
            raise StopIteration
        self.current += 1
        return self.current - 1

# Generators:
def generate_squares(n):
    for i in range(1, n+1):
        yield i ** 2

def generate_palindromes(n):
    for i in range(1, n+1):
        if str(i) == str(i)[::-1]:
            yield i

def generate_evens(n):
    for i in range(2, n+1, 2):
        yield i

def generate_powers_of_two(n):
    for i in range(n):
        yield 2 ** i

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

def generate_primes(n):
    for i in range(2, n+1):
        if is_prime(i):
            yield i

# --------------------------
# 2. Lambda Functions
# --------------------------

sum_lambda = lambda x, y: x + y
square_lambda = lambda x: x ** 2
even_odd_lambda = lambda x: "Even" if x % 2 == 0 else "Odd"
concat_lambda = lambda s1, s2: s1 + s2
max_of_three_lambda = lambda a, b, c: max(a, b, c)

from functools import reduce

squares_of_even = lambda lst: list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, lst)))
product_of_positive = lambda lst: reduce(lambda x, y: x * y, filter(lambda x: x > 0, lst))
double_odds = lambda lst: list(map(lambda x: x*2, filter(lambda x: x % 2 != 0, lst)))
sum_of_cubes = lambda lst: sum(map(lambda x: x**3, lst))
filter_primes = lambda lst: list(filter(is_prime, lst))

# --------------------------
# 3. OOP: Encapsulation, Inheritance, Polymorphism
# --------------------------

# Encapsulation:
class BankAccount:
    def __init__(self):
        self.__balance = 0

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if amount <= self.__balance:
            self.__balance -= amount

    def check_balance(self):
        return self.__balance

# Person class:
class Person:
    def __init__(self, name, email):
        self.__name = name
        self.__email = email

    def set_email(self, email):
        self.__email = email

    def get_email(self):
        return self.__email

# Access Modifiers:
# public: default, accessible everywhere
# protected (_var): accessible in class and subclasses
# private (__var): accessible only in the class

# Inheritance and Polymorphism:
class Animal:
    def make_sound(self):
        print("Generic animal sound")

    def move(self):
        print("Animal moves")

class Dog(Animal):
    def make_sound(self):
        print("Woof!")

    def move(self):
        print("Dog runs")

class Mammal:
    def reproduce(self):
        print("Giving birth to live young")

class DogMammal(Dog, Mammal):
    pass

class GermanShepherd(Dog):
    def make_sound(self):
        print("Bark!")

# Constructor Overloading:
class AnimalWithInit:
    def __init__(self, name):
        self.name = name

class DogWithInit(AnimalWithInit):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

# --------------------------
# 4. Abstraction
# --------------------------

from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

# --------------------------
# 5. Decorators & Special Methods
# --------------------------

def decorator_func(func):
    def wrapper(*args, **kwargs):
        print("Before function call")
        result = func(*args, **kwargs)
        print("After function call")
        return result
    return wrapper

@decorator_func
def greet():
    print("Hello")

def metadata_decorator(func):
    from functools import wraps
    @wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

# Static/Class Methods:
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

class Employee:
    count = 0
    def __init__(self):
        Employee.count += 1

    @classmethod
    def get_employee_count(cls):
        return cls.count

class StringFormatter:
    @staticmethod
    def reverse_string(s):
        return s[::-1]

class Circle:
    @classmethod
    def calculate_area(cls, radius):
        return 3.14 * radius ** 2

class TemperatureConverter:
    @staticmethod
    def celsius_to_fahrenheit(c):
        return (c * 9/5) + 32

# Dunder Methods:
class Book:
    def __init__(self, title):
        self.title = title

    def __str__(self):
        return f"Book: {self.title}"

    def __len__(self):
        return len(self.title)

    def __add__(self, other):
        return self.title + other.title

    def __getitem__(self, key):
        return self.title[key]

# Iterators:
class MyIterator:
    def __init__(self, data):
        self.data = data
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.data):
            raise StopIteration
        val = self.data[self.index]
        self.index += 1
        return val

# Property Decorators:
class Product:
    def __init__(self, price):
        self.__price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value > 0:
            self.__price = value

    @price.deleter
    def price(self):
        del self.__price

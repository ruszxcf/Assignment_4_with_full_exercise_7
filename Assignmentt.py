import math
import os
import random
print("Task 1")
print("Math Module")
radius = 5
square_root = math.sqrt(25)
rounded_up = math.ceil(4.2)
print("Pi value:", math.pi)
print("Square root of 25:", square_root)
print("Ceil of 4.2:", rounded_up)
print("\n")


print("Dice Roll...")

def roll_dice():
    return random.randint(1, 6)

for i in range(5):
    result = roll_dice()
    print(f"Roll {i+1}: {result}")
print("\n")

print("OS module")
current_dir = os.getcwd()
print("Current directory:", current_dir)
files_list = os.listdir(current_dir)
print("Files in directory:", files_list)

file_to_check = "main.py"
if os.path.exists(file_to_check):
    print(f"File '{file_to_check}' exists")
else:
    print(f"File '{file_to_check}' does not exist")
print("\n")



from random import choice, shuffle
fruits = ["vodka", "cigarette", "orange", "pivo"]
random_fruit = choice(fruits)
print("Random fruit:", random_fruit)
print("List before shuffle:", fruits)
shuffle(fruits)
print("List after shuffle:", fruits)
print("\n")


print("Custom package")
from mypackage.utils import greet, is_positive
from mypackage.helpers import double_number
greeting_message = greet("Ronaldo")
print(greeting_message)

test_number = -6
if is_positive(test_number):
    print(f"Number {test_number} is positive")
else:
    print(f"Number {test_number} is negative or zero")
print("Doubled number 7:", double_number(7))
print("-----------------------------------------------")



import unittest
print("Task 2")
print("Functions")

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    else:
        return a / b

print("Testing multiply of 3 and 4:", multiply(3, 4))
print("Testing divide of 10 and 2:", divide(10, 2))
print("\n")


class TestMath(unittest.TestCase):

    def test_multiply_positive(self):
        self.assertEqual(multiply(3, 4), 12)

    def test_multiply_negative(self):
        self.assertEqual(multiply(-2, 5), -10)

    def test_divide_normal(self):
        self.assertEqual(divide(10, 2), 5.0)
        self.assertTrue(divide(10, 2) > 0)
        self.assertFalse(divide(10, 2) == 0)

    def test_divide_by_zero(self):
        self.assertRaises(ValueError, divide, 10, 0)

if __name__ == "__main__":
    unittest.main()
print("-----------------------------------------------")



print("Task 3")

def logger(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}...")
        result = func(*args, **kwargs)
        print("Done.")
        return result
    return wrapper


@logger

def add_numbers(a, b):
    print(f"  Sum is {a + b}")



@logger
def say_goodbye():
    print(" - Goodbye!")


add_numbers(6, 7)
print("\n")
say_goodbye()
print("\n")


def repeat(n):
    def decorator(func):
        def wrapper(*args, **kwargs):
            for i in range(n):
                func(*args, **kwargs)
        return wrapper
    return decorator


@repeat(3)
def say_hello():
    print("  Hello!")


say_hello()
print("\n")


def require_positive(func):
    def wrapper(*args, **kwargs):
        for num in args:
            if num <= 0:
                print("  Error: must be positive!")
                return
        return func(*args, **kwargs)
    return wrapper


@require_positive
def area(length, width):
    print(f"  Area is: {length * width}")


print("Trying area of (5, 4):")
area(5, 4)


print("Trying area of (-3, 6):")
area(-3, 6)
print("\n")

# my comment:
# decorators work from top to the bottom.
# @logger makes Calling... .
# @repeat calls the program.
# only after everything is done, logger is 'done'.

@logger
@repeat(2)
def test_stack():
    print(" - Function is running!")

test_stack()
print("-----------------------------------------------")



print("Task 4")
class Countdown:

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current < 0:
            raise StopIteration
        else:
            number = self.current
            self.current = self.current - 1
            return number

print("Counting down from 5:")
for num in Countdown(5):
    print(num)
print("\n")


class EvenNumbers:

    def __init__(self, limit):
        self.current = 0
        self.limit = limit

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.limit:
            raise StopIteration
        else:
            number = self.current
            self.current = self.current + 2
            return number


print("Even numbers up to 10 (using for loop):")
for num in EvenNumbers(10):
    print(num)

print("Even numbers up to 15 (collected into list):")
even_list = list(EvenNumbers(15))
print(even_list)
print("\n")

print("FibonacciIterator")


class FibonacciIterator:

    def __init__(self, n):
        self.n = n
        self.count = 0
        self.a = 0
        self.b = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.count >= self.n:
            raise StopIteration
        else:
            fib_number = self.a
            next_fib = self.a + self.b
            self.a = self.b
            self.b = next_fib
            # Увеличиваем счетчик
            self.count = self.count + 1
            return fib_number

print("First 7 Fibonacci numbers:")
for num in FibonacciIterator(7):
    print(num)
print("\n")


print("Manual next() and StopIteration")

manual_iterator = Countdown(2)

print("Calling next() 1st time:", next(manual_iterator))
print("Calling next() 2nd time:", next(manual_iterator))
print("Calling next() 3rd time:", next(manual_iterator))

print("Calling next() 4th time:")
try:
    result = next(manual_iterator)
    print(result)
except StopIteration:
    print("Caught exception: StopIteration raised!")

print("-----------------------------------------------")



import sys
print("Task 5")
print("Squares Generator")

def squares(n):
    for i in range(1, n + 1):
        yield i * i

print("Squares from 1 to 5:")
for num in squares(5):
    print(num)
print("\n")

print("Infinite Generator")

def natural_numbers():
    current = 1
    while True:
        yield current
        current = current + 1

print("First 10 values from infinite generator using next():")
gen = natural_numbers()

print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print("\n")


print("Read Words Generator")

def read_words(text):
    words_list = text.split()
    for word in words_list:
        yield word

sample_text = "Python is very powerful"
print(f"Reading words from text: '{sample_text}'")

for single_word in read_words(sample_text):
    print(single_word)
print("\n")


print("Memory Usage Comparison")

n = 1000000
list_version = [i * i for i in range(1, n + 1)]
gen_version = (i * i for i in range(1, n + 1))

list_size = sys.getsizeof(list_version)
gen_size = sys.getsizeof(gen_version)

print(f"Size of list for {n} elements: {list_size} bytes")
print(f"Size of generator for {n} elements: {gen_size} bytes")

# EXPLANATION:
# The List takes about 8 megabytes.
# This happens because the list creates and stores ALL 1,000,000 numbers
# in RAM at the same time.
#
# The Generator takes almost no memory, only about 100 bytes.
# It doesn't matter if N is one million or one billion.
# This happens because the generator does not store the numbers.
# It only remembers the formula and creates one number at a time when we ask for it.

print("-----------------------------------------------")



import re
print("Task 6")

print("Search Version")
text_version = "Welcome to Python 3.11"

match_version = re.search(r"\d+\.\d+", text_version)

if match_version:
    print("Found version:", match_version.group())
else:
    print("Version not found")
print("\n")


print("Validate Username")
username_pattern = r"^[a-zA-Z]\w{2,}$"

user1 = "alex_123"
user2 = "12alex"
user3 = "yo"

if re.match(username_pattern, user1):
    print(f"Username '{user1}' is: Valid")
else:
    print(f"Username '{user1}' is: Invalid")


if re.match(username_pattern, user2):
    print(f"Username '{user2}' is: Valid")
else:
    print(f"Username '{user2}' is: Invalid")


if re.match(username_pattern, user3):
    print(f"Username '{user3}' is: Valid")
else:
    print(f"Username '{user3}' is: Invalid")
print("\n")


print("Find All Emails")
text_emails = "Contact us at support@aitu.edu.kz for help."

email_pattern = r"[\w\.-]+@[\w\.-]+\.[\w]+"
emails_list = re.findall(email_pattern, text_emails)

print("Extracted emails:", emails_list)
print("\n")


print("Censor Phone Numbers")
text_phones = "Call 701-234-5678 or 705-226-9687 for support."
phone_pattern = r"\d{3}-\d{3}-\d{4}"

censored_text = re.sub(phone_pattern, "***-***-****", text_phones)

print("Original text:", text_phones)
print("Censored text:", censored_text)
print("\n")


print("Validate Password")


def validate_password(pw):
    if len(pw) < 8:
        return False

    if not re.search(r"[A-Z]", pw):
        return False

    if not re.search(r"\d", pw):
        return False

    if not re.search(r"[!@#$%-]", pw):
        return False

    return True

pass1 = "Secret1!"
pass2 = "easy"
pass3 = "NoSpecial123"

print(f"Password '{pass1}' result:", validate_password(pass1))
print(f"Password '{pass2}' result:", validate_password(pass2))
print(f"Password '{pass3}' result:", validate_password(pass3))

print("-----------------------------------------------")




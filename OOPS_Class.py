
# 01. Create a Car class with start() and stop() methods. 
class Car:
    def start(self):
        print("Car started.")

    def stop(self):
        print("Car stopped.")

engine = Car()
engine.start()
engine.stop()




# 02. Create a Calculator class with addition, subtraction, multiplication and division methods. 

class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b != 0:
            return a / b
        else:
            return "Cannot divide by zero."

print(Calculator().add(5, 3))        # Output: 8
print(Calculator().subtract(5, 3))   # Output: 2
print(Calculator().multiply(5, 3))   # Output: 15
print(Calculator().divide(9, 3))     # Output: 3.0


# 03. Create a Student class with study(), play() and attend_class() methods. 

class Student:
    def study(self):
        print("Student is studying.")

    def play(self):
        print("Student is playing.")

    def attend_class(self):
        print("Student is attending class.")

x=Student()
x.study()
x.play()



# 04. Create a Mobile class with make_call(), send_message() and take_photo() methods. 

class Mobile:
    def make_call(self):
        print("Making a call")

    def send_message(self):
        print("Sending a message")

    def take_photo(self):
        print("Taking a photo")


m = Mobile()

m.make_call()
m.send_message()
m.take_photo()

# 05. Create a Bank class with deposit() and withdraw() methods that accept and display an amount. 

class Bank:
    def deposit(self, amount):
        print("Deposited amount:", amount)

    def withdraw(self, amount):
        print("Withdrawn amount:", amount)


b = Bank()

b.deposit(5000)
b.withdraw(2000)

# 06. Create a Rectangle class with methods to calculate area and perimeter. 

class Rectangle:
    def area(self, length, width):
        return length * width

    def perimeter(self, length, width):
        return 2 * (length + width)


r = Rectangle()

print("Area:", r.area(10, 5))
print("Perimeter:", r.perimeter(10, 5))

# 07. Create a Number class with a method to check whether a number is even or odd. 
class Number:
    def check_even_odd(self, num):
        if num % 2 == 0:
            print("Even Number")
        else:
            print("Odd Number")


n = Number()

n.check_even_odd(10)
n.check_even_odd(7)


# 08. Create a Temperature class with methods to convert Celsius to Fahrenheit and vice versa. 

class Temperature:
    def celsius_to_fahrenheit(self, c):
        return (c * 9/5) + 32

    def fahrenheit_to_celsius(self, f):
        return (f - 32) * 5/9


t = Temperature()

print(t.celsius_to_fahrenheit(100))
print(t.fahrenheit_to_celsius(98.6))

# 09. Create a StringOperations class with methods to reverse a string, count vowels and check for a palindrome.

class StringOperations:
    def reverse_string(self, s):
        return s[::-1]

    def count_vowels(self, s):
        count = 0

        for ch in s.lower():
            if ch in "aeiou":
                count += 1

        return count

    def palindrome(self, s):
        if s == s[::-1]:
            return "Palindrome"
        else:
            return "Not Palindrome"


obj = StringOperations()

print(obj.reverse_string("python"))
print(obj.count_vowels("education"))
print(obj.palindrome("madam"))


# 10. Create a ListOperations class with methods to find the largest number, smallest number and sum of elements

class ListOperations:
    def largest(self, numbers):
        return max(numbers)

    def smallest(self, numbers):
        return min(numbers)

    def total(self, numbers):
        return sum(numbers)


obj = ListOperations()

numbers = [10, 20, 5, 40, 15]

print("Largest:", obj.largest(numbers))
print("Smallest:", obj.smallest(numbers))
print("Sum:", obj.total(numbers))


# 01. Create a Car class with start() and stop() methods. Create two objects and call both methods. 

class Car:

    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")


car1 = Car()
car2 = Car()

car1.start()
car1.stop()

car2.start()
car2.stop()

# 02. Create a Student class with study() and play() methods. Create three objects and call the methods. 
class Student:

    def study(self):
        print("Student is studying")

    def play(self):
        print("Student is playing")


s1 = Student()
s2 = Student()
s3 = Student()

s1.study()
s1.play()

s2.study()
s2.play()

s3.study()
s3.play()

# 03. Create a Calculator class. Create two objects and perform calculations using different numbers.
class Calculator:

    def addition(self, a, b):
        return a + b

    def subtraction(self, a, b):
        return a - b

    def multiplication(self, a, b):
        return a * b

    def division(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b


c1 = Calculator()
c2 = Calculator()

print(c1.addition(10, 20))
print(c1.subtraction(50, 20))

print(c2.multiplication(5, 6))
print(c2.division(100, 5))

# 04. Create a Laptop class with power_on() and power_off() methods. Create two objects. 
class Laptop:

    def power_on(self):
        print("Laptop powered on")

    def power_off(self):
        print("Laptop powered off")


l1 = Laptop()
l2 = Laptop()

l1.power_on()
l1.power_off()

l2.power_on()
l2.power_off()

# 05. Create a Fan class with switch_on(), switch_off() and change_speed() methods. Create three objects. 
class Fan:

    def switch_on(self):
        print("Fan switched on")

    def switch_off(self):
        print("Fan switched off")

    def change_speed(self, speed):
        print("Fan speed:", speed)


f1 = Fan()
f2 = Fan()
f3 = Fan()

f1.switch_on()
f1.change_speed(1)
f1.switch_off()

f2.switch_on()
f2.change_speed(3)
f2.switch_off()

f3.switch_on()
f3.change_speed(5)
f3.switch_off()

# 06. Create a Mobile class with call() and message() methods. Create two objects and pass different phone numbers. 

class Mobile:

    def call(self, number):
        print("Calling:", number)

    def message(self, number):
        print("Sending message to:", number)


m1 = Mobile()
m2 = Mobile()

m1.call("9876543210")
m1.message("9876543210")

m2.call("9123456780")
m2.message("9123456780")

# 07. Create a Shape class with methods to calculate the area of a square and circle. Create two objects and pass different values. 
class Shape:

    def square_area(self, side):
        return side * side

    def circle_area(self, radius):
        return 3.14 * radius * radius


s1 = Shape()
s2 = Shape()

print("Square Area:", s1.square_area(5))
print("Circle Area:", s1.circle_area(7))

print("Square Area:", s2.square_area(10))
print("Circle Area:", s2.circle_area(3))

# 08. Create a Shopping class with a method to calculate a discount. Create three objects and use different amounts. 
class Shopping:

    def calculate_discount(self, amount, discount_percent):

        discount = amount * discount_percent / 100

        final_price = amount - discount

        return final_price


s1 = Shopping()
s2 = Shopping()
s3 = Shopping()

print(s1.calculate_discount(1000, 10))
print(s2.calculate_discount(2000, 20))
print(s3.calculate_discount(5000, 30))

# 09. Create a Restaurant class with order_food() and calculate_bill() methods. Create two objects. 
class Restaurant:

    def order_food(self, food):
        print("Ordered food:", food)

    def calculate_bill(self, price, quantity):
        return price * quantity


r1 = Restaurant()
r2 = Restaurant()

r1.order_food("Biryani")
print("Bill:", r1.calculate_bill(250, 2))

r2.order_food("Pizza")
print("Bill:", r2.calculate_bill(300, 3))

# 10. Create a NumberOperations class with methods to calculate the square and cube of a number. Create three objects and pass different numbers.

class NumberOperations:

    def square(self, num):
        return num ** 2

    def cube(self, num):
        return num ** 3


n1 = NumberOperations()
n2 = NumberOperations()
n3 = NumberOperations()

print("Square:", n1.square(2))
print("Cube:", n1.cube(2))

print("Square:", n2.square(3))
print("Cube:", n2.cube(3))

print("Square:", n3.square(5))
print("Cube:", n3.cube(5))

# 01. Create a Student class with set_details() and display() methods to store and display name and age. 

class Student:

    def set_details(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


s1 = Student()

s1.set_details("Ravi", 22)

s1.display()

# 02. Create an Employee class to store employee ID, name and salary. Create three objects with different details. 

class Employee:

    def set_details(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.salary)


e1 = Employee()
e2 = Employee()
e3 = Employee()

e1.set_details(101, "Ravi", 50000)
e2.set_details(102, "Raju", 60000)
e3.set_details(103, "Kiran", 70000)

e1.display()
e2.display()
e3.display()

# 03. Create a Car class to store brand, model and colour. Display the details of two cars. 

class Car:

    def set_details(self, brand, model, colour):
        self.brand = brand
        self.model = model
        self.colour = colour

    def display(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Colour:", self.colour)


c1 = Car()
c2 = Car()

c1.set_details("Hyundai", "Creta", "White")
c2.set_details("Tata", "Nexon", "Black")

c1.display()
c2.display()


# 04. Create a BankAccount class to store account holder name and balance. Implement deposit, withdrawal and balance display methods.

class BankAccount:

    def set_details(self, name, balance):
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    def display_balance(self):
        print("Account Holder:", self.name)
        print("Balance:", self.balance)


b1 = BankAccount()

b1.set_details("Ravi", 10000)

b1.deposit(5000)
b1.withdraw(3000)
b1.display_balance()

# 05. Create a Product class to store product name, price and quantity. Calculate the total price.

class Product:

    def set_details(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_price(self):
        return self.price * self.quantity

    def display(self):
        print("Product:", self.name)
        print("Price:", self.price)
        print("Quantity:", self.quantity)
        print("Total:", self.total_price())


p1 = Product()

p1.set_details("Laptop", 50000, 2)

p1.display()

# 06. Create a Rectangle class to store length and width. Calculate area and perimeter. 

class Rectangle:

    def set_details(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

    def perimeter(self):
        return 2 * (self.length + self.width)


r1 = Rectangle()

r1.set_details(10, 5)

print("Area:", r1.area())
print("Perimeter:", r1.perimeter())

# 07. Create a StudentMarks class to store name and marks in three subjects. Calculate total and average marks. 

class StudentMarks:

    def set_details(self, name, m1, m2, m3):
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def total(self):
        return self.m1 + self.m2 + self.m3

    def average(self):
        return self.total() / 3

    def display(self):
        print("Student:", self.name)
        print("Total:", self.total())
        print("Average:", self.average())


s1 = StudentMarks()

s1.set_details("Ravi", 80, 90, 70)

s1.display()

# 08. Create a Mobile class to store brand, model and price. Implement a method to update the price. 

class Mobile:

    def set_details(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

    def update_price(self, new_price):
        self.price = new_price

    def display(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Price:", self.price)


m1 = Mobile()

m1.set_details("Samsung", "Galaxy S24", 70000)

m1.display()

m1.update_price(65000)

m1.display()

# 09. Create a Counter class with methods to initialize, increment, decrement and display the count. Create two independent counters. 

class Counter:

    def initialize(self, count):
        self.count = count

    def increment(self):
        self.count += 1

    def decrement(self):
        self.count -= 1

    def display(self):
        print("Count:", self.count)


c1 = Counter()
c2 = Counter()

c1.initialize(10)
c2.initialize(20)

c1.increment()
c1.increment()

c2.decrement()

c1.display()
c2.display()

# 10. Create a ShoppingCart class with methods to initialize an empty cart, add items, remove items and display items. Create two independent carts.

class ShoppingCart:

    def initialize(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
        else:
            print("Item not found")

    def display(self):
        print("Cart Items:", self.items)


cart1 = ShoppingCart()
cart2 = ShoppingCart()

cart1.initialize()
cart2.initialize()

cart1.add_item("Laptop")
cart1.add_item("Mouse")
cart1.add_item("Keyboard")

cart2.add_item("Mobile")
cart2.add_item("Charger")

cart1.remove_item("Mouse")

cart1.display()
cart2.display()

# Use __init__() to initialize instance variables in every program. 
# 01. Create a Student class that accepts name, age and roll number during object creation. Display the details. 

class Student:

    def __init__(self, name, age, roll_no):
        self.name = name
        self.age = age
        self.roll_no = roll_no

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Roll Number:", self.roll_no)


s1 = Student("Ravi", 22, 101)

s1.display()

# 02. Create an Employee class that accepts employee ID, name and monthly salary. Calculate annual salary.

class Employee:

    def __init__(self, emp_id, name, monthly_salary):
        self.emp_id = emp_id
        self.name = name
        self.monthly_salary = monthly_salary

    def annual_salary(self):
        return self.monthly_salary * 12

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Annual Salary:", self.annual_salary())


e1 = Employee(101, "Ravi", 50000)

e1.display()


# 03. Create a Car class that accepts brand, model, colour and price. Create three objects and display their details. 

class Car:

    def __init__(self, brand, model, colour, price):
        self.brand = brand
        self.model = model
        self.colour = colour
        self.price = price

    def display(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Colour:", self.colour)
        print("Price:", self.price)


c1 = Car("Hyundai", "Creta", "White", 1500000)
c2 = Car("Tata", "Nexon", "Black", 1200000)
c3 = Car("Maruti", "Swift", "Red", 800000)

c1.display()
c2.display()
c3.display()

# 04. Create a BankAccount class that accepts account number, holder name and initial balance. Implement deposit and withdrawal. Prevent insufficient-balance withdrawals. 

class BankAccount:

    def __init__(self, account_no, name, balance):
        self.account_no = account_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposited:", amount)
        else:
            print("Invalid deposit amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    def display_balance(self):
        print("Account Holder:", self.name)
        print("Balance:", self.balance)


b1 = BankAccount(12345, "Ravi", 10000)

b1.deposit(5000)
b1.withdraw(3000)
b1.withdraw(20000)
b1.display_balance()

# 05. Create a Circle class that accepts radius. Calculate area and circumference. 

class Circle:

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

    def circumference(self):
        return 2 * 3.14 * self.radius


c1 = Circle(7)

print("Area:", c1.area())
print("Circumference:", c1.circumference())

# 06. Create a Book class that accepts title, author and price. Implement a method to apply a discount. 

class Book:

    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def apply_discount(self, discount):
        self.price -= self.price * discount / 100

    def display(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price:", self.price)


b1 = Book("Python Basics", "Ravi", 1000)

b1.apply_discount(20)

b1.display()

# 07. Create a StudentResult class that accepts name and marks in five subjects. Calculate total, average and grade using a grading scale of your choice. 

class StudentResult:

    def __init__(self, name, m1, m2, m3, m4, m5):
        self.name = name
        self.marks = [m1, m2, m3, m4, m5]

    def total(self):
        return sum(self.marks)

    def average(self):
        return self.total() / 5

    def grade(self):
        avg = self.average()

        if avg >= 90:
            return "A+"
        elif avg >= 80:
            return "A"
        elif avg >= 70:
            return "B"
        elif avg >= 60:
            return "C"
        elif avg >= 50:
            return "D"
        else:
            return "F"

    def display(self):
        print("Name:", self.name)
        print("Total:", self.total())
        print("Average:", self.average())
        print("Grade:", self.grade())


s1 = StudentResult("Ravi", 85, 90, 80, 95, 88)

s1.display()

# 08. Create a ShoppingCart class that initializes an empty list during object creation. Implement methods to add, remove and display products. 

class ShoppingCart:

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product):
        if product in self.products:
            self.products.remove(product)
        else:
            print("Product not found")

    def display(self):
        print("Products:", self.products)


cart1 = ShoppingCart()

cart1.add_product("Laptop")
cart1.add_product("Mouse")
cart1.add_product("Keyboard")

cart1.remove_product("Mouse")

cart1.display()

# 09. Create an EmployeeAttendance class that accepts name, total working days and present days. Calculate absent days and attendance percentage. 

class EmployeeAttendance:

    def __init__(self, name, total_days, present_days):
        if total_days <= 0:
            raise ValueError("Total working days must be positive")
        if not 0 <= present_days <= total_days:
            raise ValueError("Invalid present days")

        self.name = name
        self.total_days = total_days
        self.present_days = present_days

    def absent_days(self):
        return self.total_days - self.present_days

    def attendance_percentage(self):
        return (self.present_days / self.total_days) * 100

    def display(self):
        print("Name:", self.name)
        print("Absent Days:", self.absent_days())
        print("Attendance:", self.attendance_percentage(), "%")


e1 = EmployeeAttendance("Ravi", 30, 25)

e1.display()

# 10. Create an ATM class that accepts account holder name, PIN and initial balance. Implement PIN verification, deposit, withdrawal and balance enquiry.

class ATM:

    def __init__(self, name, pin, balance):
        self.name = name
        self.pin = pin
        self.balance = balance

    def verify_pin(self, pin):
        return self.pin == pin

    def deposit(self, pin, amount):
        if not self.verify_pin(pin):
            print("Invalid PIN")
        elif amount <= 0:
            print("Invalid amount")
        else:
            self.balance += amount
            print("Deposited:", amount)

    def withdraw(self, pin, amount):
        if not self.verify_pin(pin):
            print("Invalid PIN")
        elif amount <= 0:
            print("Invalid amount")
        elif amount <= self.balance:
            self.balance -= amount
            print("Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    def balance_enquiry(self, pin):
        if self.verify_pin(pin):
            print("Balance:", self.balance)
        else:
            print("Invalid PIN")


atm1 = ATM("Ravi", 1234, 10000)

atm1.deposit(1234, 5000)
atm1.withdraw(1234, 3000)
atm1.balance_enquiry(1234)
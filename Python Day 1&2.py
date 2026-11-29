#!/usr/bin/env python
# coding: utf-8

# In[ ]:


#1. Print Hello QA World

print("Hello QA World")


# In[ ]:


#2. Greet the user

name = input("Enter your name: ")
print(f'Hello {name}')


# In[ ]:


#3. Simple Calculator

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("Addition:", a+b)
print("Subtraction:", a-b)
print("Multiplication:", a*b)

if b != 0:
    print("Division:", a/b)
else:
    print("Cannot divide by zero")


# In[ ]:


#4. Swap two variables

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

temp = a
a = b
b = temp

print("a =", a)
print("b =", b)


# In[ ]:


#5. Check data type

a = 10
b = 10.5
c = "Hello"
d = True

print(type(a))
print(type(b))
print(type(c))
print(type(d))


# In[ ]:


#6. Type Conversion

a = "10"

b = int(a)
c = float(a)

print(b)
print(c)


# In[ ]:


#7. Compare two numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print(f'{a} is greater')
elif a < b:
    print(f'{b} is greater')
else:
    print("Both numbers are equal")


# In[ ]:


#8. Area of a rectangle

length = int(input("Enter length: "))
width = int(input("Enter width: "))

area = length * width

print("Area of rectangle:", area)


# In[ ]:


#9. Armstrong Number Checker

a = int(input("Enter a number: "))
num = a
total = 0
power = len(str(a))

while a > 0:
    rem = a % 10
    total = total + rem**power
    a = a // 10

if total == num:
    print(f'{num} is an Armstrong number')
else:
    print(f'{num} is not an Armstrong number')


# In[ ]:


#10(A). Palindrome - String way

a = input("Enter a string: ")
rev = a[::-1]

if a == rev:
    print(f'{a} is a palindrome')
else:
    print(f'{a} is not a palindrome')


# In[ ]:


#10(B). Palindrome - Integer way

a = int(input("Enter a number: "))
num = a
rev = 0

while a > 0:
    rem = a % 10
    rev = rev*10 + rem
    a = a // 10

if rev == num:
    print(f'{num} is a palindrome')
else:
    print(f'{num} is not a palindrome')


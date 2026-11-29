
'''
print ("Hello World")

import sys
print(sys.version)

x = 5
y = "hello world"

print(x)
print(y)

print("Hello world"); print("have a nice day"); print("learning python is nice")

print('hello', end = ' ')
print('I print in same line')

print(3+5)


x,y,z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)

fruits = [ "Orange", "Banana", "Cherry"]
x,y,z = fruits
print(x)
print(y)
print(z)

(green,yellow,red) = fruits
print(green)
print(yellow)
print(red)

fruits2 = ["Orange", "Banana", "Cherry","Apple","Watermelon"]
(green,yellow,*red) = fruits2
print(green)
print(yellow)
print(red)

(green,*yellow,red) = fruits2
print(green)
print(yellow)
print(red)

(*green,yellow,red) = fruits2
print(green)
print(yellow)
print(red)



x = "awesome"
# x is Global Variable 

def myfunc():
  x = "fantastic"
  # 
  print("Python is " + x)

myfunc()

print("Python is " + x)


def myfunc():
  global x
  x = "fantastic"

  myfunc()

  
x = ("apple", "banana", "cherry")
print(type(x))

x=5
print(complex(5))

txt = "Hello World"
x = txt[0]
print(x)

x = 'Welcome'
print(x[3:5])

print(bool("abc"))

print(bool(0))

print(15/3)

print(15//3)


print([1,2] is [1,2])

x = "Python Programming"


print("Python" in x)
print("python" in x)
print("Java" not in x)

x = bytes(5)

#display x:
print(x)

#display the data type of x:
print(type(x)) 


x = bytearray(5)

#display x:
print(x)

#display the data type of x:
print(type(x)) 
'''
import random

print(random.randrange(1, 10))

print("Hello from feature-search branch")
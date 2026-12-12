print("hello world ")
# print function

# if else

print("******************************************************************************")
if 5>2:
    print("5 is greater than 2")
else:
    print("5 is lesser than num")
# variables

print("******************************************************************************")
x = 5
y = "hello world"
print (y)
""" global cariable can used by  both inside and outside in function."""

print("******************************************************************************")
x ="awesome "

def myfun():  #create function 
    print("python is " + x)  #body of function

myfun() #end of function

print("******************************************************************************")
x = "awesome"

def myfunc():
  x = "fantastic"
  #if we use global keyword ,the variable will be global scope
  global z
  z = " easier to learn"
  print("Python is " + x)

myfunc()
#thank to global function commmand shouldnt need be in funvtion.
print("Python is " + z)

#output dosent include fantastic.so global function all command should be inside.
print("Python is " + x)

print("******************************************************************************")

x1 = int(1)
print(x1)

for x in "banana":
  print(x)

"""outbut should be b
                    a
                    n
                    a
                    n
                    a  .that will show this order."""


print("******************************************************************************")
a = "Hello  World"
print(len(a))#len function will count number of world including ""
print("******************************************************************************")
txt = "The best things in life are free!"
print("free" in txt) #this will only show two optin .true or false.

print("******************************************************************************")
b = "Hello, World!"
print(b[2:5]) #output should be all the characters 2 to 5.

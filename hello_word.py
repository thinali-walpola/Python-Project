print("Hello World")
print("I am",35,"years old")
print(3*6)
print(10+25)
x=15
y=10
print(x+y)
if x>y:
 print(x)
else:
 print(y)
age =18
if age>=18:
    print("you are adult.")
else:
    print("you are minor.")
is_logged_in =True
if is_logged_in:
    print("Welcome Back")
username=""
display_name =username if username else "Guest"
print("welcome,", display_name)
a=200
b=33
c=500
if a>b and c<a:
    print("both condition is True")
else:
    print("only one condition is True")
age =25
is_student =False
has_discount_code =True
if(age<18 or age>65)and not is_student or has_discount_code:
    print("discount has applied")
day =4
match day:
    case 1|2|3|4|5:
        print("today is a weekday")
    case 6|7:
        print("i love weekends")
month= 5
day=4
match day:
    case 1|2|3|4|5 if month==4:
        print("A weekday in April")
    case 1|2|3|4|5 if month==5:
        print("A weekday in May")
    case _:
        print("No match")
x = 1
while x <= 5:
    print(x)
    if x == 3:
        break
    x += 1
x = 0
while x < 5:
    x += 1
    if x == 3:
        continue
    print(x)

correct_password = "python123"
attempts = 0
max_attempts = 5

while attempts < max_attempts:
    password = input("Enter your password: ")
    attempts += 1
    
    if password == "":
        print("You entered nothing! Try again.")
        continue  # skip this attempt without counting it
    
    if password == correct_password:
        print("Access granted!")
        break  # stop the loop because password is correct
    else:
        print(f"Wrong password! Attempts left: {max_attempts - attempts}")

else:
    # runs only if the loop finished without a correct password
    print("Access denied! Too many attempts.")
    


def print_numbers(n):
    for i in range(1, n+1):
        print(i)

print_numbers(5)


def skip_or_stop(numbers):
    for num in numbers:
        if num < 0:
            continue   # skip negative numbers
        if num > 10:
            break      # stop if number > 10
        print(num)

skip_or_stop([1, 3, -2, 5, 12, 7])
def my_function(fname):
    print(fname + "Refsnes")
my_function("Email")
my_function("Tobias")
my_function("Linux")




































































        

# functions with parameters and arguments

def greet(name):
    print("Hi",name)
    print("Good morning",name,"welcome to Modcom")

greet("Adrian")

# function to add two numbers
def add(num1,num2):
    sum=num1+num2
    print("The sum is",sum)
add(20,60)
add(30,40)

def subtract(num1,num2):
    sub=num1-num2
    print("The difference is",sub)
subtract(80,20)

def multiply(num1,num2):
    product=num1*num2
    print("The product is",product)
multiply(5,4)

def divide(num1,num2):
    divide=num1/num2
    print("The division is",divide)
divide(75,3)

def modulus(num1,num2):
    modulus=num1%num2
    print("The remainder is",modulus)
modulus(25,3)

def floor_division(num1,num2):
    floor_division=num1//num2
    print("It goes wholly",floor_division,"times")
floor_division(25,3)

def simple_interest(p,r,t):
    si=p*r*t/100
    print("The simple interest is",si)
simple_interest(1500,25,1)

def area_of_triangle(h,b):
    A=0.5*h*b
    print("The area  of a triangle is",A)
area_of_triangle(5,4)

def Body_Mass_Index(weight_kg,height_cm):
    BMI= weight_kg/(height_cm**2)
    print("The your BMI is",BMI)
Body_Mass_Index(60,176)


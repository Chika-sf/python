
def voting():
    age=15
    if age>=18:
        print("vote")
    else:
        print("underage")
voting()



def divisible():
    for number in range(50,101):
        if number%3==0 and number%5==0:
            print("fizzbuzz")
        elif number%3==0:
            print("fizz")
        elif number%5==0:
            print("buzz")
        else:
            print(number)
divisible()

print("The even numbers from 100-120")
def even():
    for number in range(100,121):
        if number%2==0:
         print(number)
even()

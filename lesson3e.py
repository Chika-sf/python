

number=75
if number%3 and number%5==0:
         print("fizzbuzz")
             

elif number%3==0:
        print("fizz")
elif number%5==0:
      print("buzz")
else:
        print("not a number")

# create a incident where if a nummber is divisible by 3 
# it prints divisible by 3 and if divisible 5 then prints divisible by 5 
# and when divisible by both should print divisible by both

num=int(input("enter number"))

if num%3==0 and num%5==0:
        print(num,"divisible by both")
elif num%3==0:
        print(num,"divisible by 3")
elif num%5==0:
        print(num,"divisible by 5")
else:
        print(num)
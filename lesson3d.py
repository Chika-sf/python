# logical operator

# marks=101
marks=float(input("Enter your marks: "))

if marks >=0 and marks <=20:
    print("Failed")

elif marks >=21 and marks <=40:
    print("Below average")

elif marks >=41 and marks <=60:
    print("Above average")

elif marks >=61 and marks <=100:
    print("Excellent")

else:
    print("Invalid marks")
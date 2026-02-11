# dictionary
# is a collection of key value pairs

person={

    "firstname":"john",
    "lastname":"Doe",
    "age":20,
    "salary":5000,
    "favourite_colors":["Blue","green","Yellow"]

}
print(person)

# accessing an item in the dictionary
print(person["age"])
print(person["salary"])
print(person["favourite_colors"])

# updating items on the dictionary
person["age"]=34

print(person)

person["salary"]=20000
print(person)

person['firstname']="Adrian"
print(person)

person["lastname"]="Chika"
print(person)

# adding items on the dictionary

person["passport"]="aq123r8"
print(person)

person["Hobbies"]=["Swimming","Reading novels","Riding bike"]
print(person)

# deleting an item on the dictionary
del person["firstname"]
print(person)
del person["lastname"]
print(person)

person["name"]="John Doe"
print(person)
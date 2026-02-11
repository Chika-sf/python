# nested if

age=18
weight=50

if age>=18:
    if weight>=50:
        print("can donate")
    else:
        print("cannot donate")
else:
    print("you are underage")


is_kenyan=True
if is_kenyan:
    if age>=18:
        print("you can vote")
    else:
        print("you are underage")
else:
    print("cannot vote")


is_student=True
has_id=True

if is_student:
    if has_id:
        print("can enter the school gate")
    else:
        print("go get your id")
else:
    print("cannot enter the school gate")
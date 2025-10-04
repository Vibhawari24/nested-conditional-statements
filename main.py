medical_cause=input("did you have any medical cause Y or N")
atten=int(input("please enter attendance of your student"))
if medical_cause== "Y":
    print("you are allowed")
else:
    if atten>=75:
        print("you are allowed")
    else:
        print("you are not allowed")

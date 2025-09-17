medical = input("Do you have a medical condition \n Y for yes, N for no").upper()
if medical == "Y":
    print("You are allowed to take the exam")
else:

    ate=int(input("WHAT IS YOUR ATTENDANCE PERCENTAGE?"))
    if ate>=75:
        print("You are allowed to take the exam")
    else:
        print("You are not allowed to take the exam")
     
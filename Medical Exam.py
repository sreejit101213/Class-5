Medical_Issue = input("Do you have a medical issue? (yes/no): ")

if Medical_Issue == "yes":
    print ("You are not fit to attend the medical exam.")
else: 
    Attendance = int(input("Is your attendance more than 75%?: "))
    if Attendance >= 75:
        print ("You are allowed to attend the medical exam.")
    else:
        print ("You are not allowed to attend the medical exam.")
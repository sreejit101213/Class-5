number = int(input("Enter a number to check for whether person is a child, adult or senior citizen: "))
print ("You entered", number, "to be checked.")

if number < 18:
    print("The person is a child.")

elif number >= 18 and number < 60:
    print("The person is an adult.")

else:
    print("The person is a senior citizen.")
i = int(input("Enter a number : "))

if i > 15:
    print (i, "is a greater than 15.")
    print ("I'm in IF block")

elif i < 15:
    print (i, "is a smaller than 15.")
    print ("I'm in ELSE block")

else:
    print (i, "is equal to 15.")
    print ("I'm in ELSE block")
    print ("I'm out of  the IF & ELSE blocks")
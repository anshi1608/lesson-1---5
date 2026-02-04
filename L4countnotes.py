Amount = int(input("insert an amount"))

Note100 = Amount//100

Note50 = (Amount%100)//50

Note10 = ((Amount%100)%50)//10

print ("amount of 100 dollar notes is", Note100)
print ("amount of 50 dollar notes is", Note50)
print ("amount of 10 dollar notes is", Note10)





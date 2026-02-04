buyingprice=int(input("how much did you buy this for? "))

sellingprice=int(input("how much did you sell this for? "))

if sellingprice>buyingprice:
    print("you have made a profit. your profit is", sellingprice - buyingprice)
else:
    print("you have not made a profit, your loss is", sellingprice - buyingprice)
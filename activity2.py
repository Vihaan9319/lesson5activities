buyprice = float(input("What is the buying price? "))
sellprice = float(input("What is the selling price? "))
final = sellprice-buyprice
if sellprice > buyprice:
    print("You are earning a profit of ", final, "dollars!")
else:
    print("That is a loss!")
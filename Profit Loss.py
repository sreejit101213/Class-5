cost_price = float(input("Enter the cost price: "))
sales_price = float(input("Enter the selling price: "))

if sales_price > cost_price:
    profit = sales_price - cost_price
    print("You have made a profit of {0}".format(profit))
else:
    loss = cost_price - sales_price
    print("You have made a loss of {0}".format(loss))
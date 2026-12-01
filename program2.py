def calculate_bill(units):
    bill=0
    if units <= 100:
        bill = units * 5
    elif units <= 200:
        bill = (100 * 5) + ((units - 100) * 7)
    else:
        bill = (100 * 5) + (100 * 7) + ((units - 200) * 10)
    return bill
n=int(input("Enter the number of customers: "))
for i in range(1, n+1):
    name=input("Enter customer name: ")
    units=int(input("Enter units consumed by {}: ".format(name)))
    total_bill = calculate_bill(units)
    print("Customer Name: ", name)
    print("Units Consumed: ", units)
    print("Total Bill: ", total_bill)
print("My Full name:", "Liban Ali")


print("ORDER" + "" + "SLIP")
print("-" * 10)

customer_name = input("Enter customer name")
item_sew = input("Item to Sew")
pieces = int(input("Enter how many pieces?"))
price_per_piece = float(input("Enter price per piece"))
deposit_paid = float(input("Enter deposit paid"))
print("Deposit paid:", deposit_paid)
total_price = pieces * price_per_piece

balance = total_price - deposit_paid

print("ORDER SLIP \n") 
print("-" * 10)
print("Customer:", customer_name)
print("order", item_sew, pieces, sep= "|")
print("Total price", total_price, "Deposit paid", deposit_paid, "Balance:", balance)      

print("Thank you", end="!")
print("See you soon")

# price_per_piece uses float as it may be a decimal number while
#pieces uses integer as it is a whole number.


#text = input("pieces again.")
#print(text+1)
# in the above the error it generates:TypeError: can only concatenate str (not "int") to str
# The error above is corrected as per below:
text = int(input("pieces again."))
print(text+1)

# customer_phone_number
# total_price
# delivery_date
# number_of_pieces

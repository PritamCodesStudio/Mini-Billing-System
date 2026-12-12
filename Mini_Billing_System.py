print(f"======= Welcome To Our Shop! ===========\n")

product_name=input("Enter The Product Name: ")
price=float(input("Enter The Price Of The Product (Rs): "))
quantity=int(input("Enter The Quantity: "))


if price<=0 and quantity<=0:
    print(f"\nError: Price or Qauntity Must Be Greater Than Zero!")

else:
    subtotal= (price * quantity)

    if subtotal>=1000:
        discount=10
    else:
        discount=0

        discount_amount= (subtotal * discount)/100
        
        final_bill= (subtotal - discount_amount)

        print(f"\n==============================")
        print(f"       Product Receipt        ")
        print(f"==============================\n")

        print(f"Product Name: {product_name}")
        print(f"Price (Per Unit): {price:.2f} Rs")
        print(f"Qunatity: {quantity}\n")

        print(f"Total Amount:{subtotal:.2f} Rs")
        print(f"Discount Applicable: {discount:.2f} %")
        print(f"Discounted Amount: {discount_amount:.2f} Rs")
        print(f"Final Amount: {final_bill:.2f} Rs\n")

        print(f"================================")



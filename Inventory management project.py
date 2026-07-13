inventory = [
    {
        "Product Name": "Soap",
        "Price": 30,
        "Quantity": 200
    },
    {
        "Product Name": "Toothpaste",
        "Price": 100,
        "Quantity": 100
    },
    {
        "Product Name": "Moisturizer",
        "Price": 300,
        "Quantity": 50
    },
    {
        "Product Name": "Washing powder",
        "Price": 300,
        "Quantity": 50
    }
]
def add_product():
    print("ENTER PRODUCT DETAILS")
    name=input("Product Name-- ")
    qty=int(input("Product Quantity-- "))
    prc=int(input("Product Price-- "))
    print("Congratulations! New product has been added to the inventory.")
    specs={
        "Product Name": name,
        "Price": prc,
        "Quantity": qty
    }
    inventory.append(specs)
    print("-"*11,"PRODUCT SPECIFICATION","-"*11)
    print(f"{'Name':<10}{'Quantity':<15}{'Price':<10}{'Total cost':<10}")
    print(f"{name:<10}{qty:<15}{prc:<10}{qty*prc:<10}")
def view_product():
    print(" "*9,"AVAILABLE PRODUCT LIST"," "*10)
    print(f"{"Product Name":<20}{"Price":<10}{"Quantity":<10}")
    print("-"*40)
    for i in inventory:
        print(f"{i["Product Name"]:<20}{i["Price"]:<10}{i["Quantity"]:<10}")   
    print("-"*40)
def del_product():
    view_product()
    a=input("Enter the Product name that you want to delete --> ")
    x=False
    for i in inventory:
        if i["Product Name"]==a:
            x=True
            inventory.remove(i)
            print("Product deleted successfully!")
            view_product()
            break
    if x==False:
        print("Product Not Found!")
def buy_option():
    view_product()
    a=input("Enter the name of the product that you want to buy--> ")
    for i in inventory:
        if i["Product Name"]==a:
            b=int(input("Enter the quantity--> "))
            if b<=i["Quantity"]:
                print("Your desired product is In Stock!")
                x=i["Price"]*b
                print("Total Amount --> ",x)
                def payment():
                    print("Select Payment method")
                    print("1. Debit/Credit Card")
                    print("2. UPI")
                    print("3. EMI")
                    c=int(input("Enter the option number that you want to amke payment with--> "))
                    if c==1:
                        cardNum=input("Enter your 16 digit card number--> ")
                        cname=input("Enter the name on the card--> ")
                        cvv=input("Enter the CVV--> ")
                        if len(cardNum)==16 and len(cvv)==3:
                            print("Payment Successful!!")
                        else:
                            print("Wrong Credentials!")
                    elif c==2:
                        id=input("Enter your UPI-ID --> ")
                        print("Payment successful")
                    elif c==3:
                        print("Sorry! EMI is currently unavailable in your region.")
                if x>300:
                    print("Congratulation! You are eligible for 10% discount")
                    dis=x-(x/10)
                    print("Final Price--> ",dis)
                    payment()
                    print("="*40)
                    print("        PAYMENT RECIEPT")
                    print("="*40)
                    print(f"{"Product Name":<20}:{a}")
                    print(f"{"Quantity":<20}:{b}")
                    print(f"{'Price Per Unit':<20}:{i['Price']}")
                    print(f"{'Total Amount':<20}:{x}")
                    print(f"{"Discount":<20}:{"10%"}")
                    print(f"{'Final Amount':<20}:{dis}")
                    
                else:
                    payment()
                    print("="*40)
                    print("        PAYMENT RECIEPT")
                    print("="*40)
                    print(f"{"Product Name":<20}:{a}")
                    print(f"{"Quantity":<20}:{b}")
                    print(f"{'Price Per Unit':<20}:{i['Price']}")
                    print(f"{'Total Amount':<20}: {x}")
                    print(f"{"Discount":<20}:{"0"}")
                    print(f"{'Final Amount':<20}: {x}")
            else:
                print("Sorry! The product is Out of Stock.")
print("Select the role to proceed further!")
opt=input("Type 'a' for admin login and 'c' for customer login: ")
if opt=="a":
    print("Welcome to the Inventory management system!")
    print("Here are the list of tasks that you can perform--")
    tasks=("1. ADD PRODUCTS","2. VIEW PRODUCTS","3. DELETE PRODUCTS")
    for i in tasks:
        print(i)
    choice=int(input("Choose the task number which you want to perform-- "))
    if choice==1:
        add_product()
        print("Enter 'y' to see all the available products in inventory and 'n' to exit?")
        a=input()
        if a =="y":
            view_product()
        else:
            print("New product is added!!")
    elif choice==2:
        view_product()
    elif choice==3:
        del_product()
elif opt=="c":
    print("Welcome to the Inventory management system!")
    print("Here are the list of tasks that you can perform--")
    options=("1. VIEW PRODUCTS","2. BUY NOW")
    for i in options:
        print(i)
    b=int(input("Select the option that you want to proceed with --> "))
    if b==1:
        view_product()
        a=input("If you want to buy anything from the listed items, Enter 'y' otherwise enter 'n'.")
        if a=="y":
            buy_option()
    if b==2:
        buy_option()
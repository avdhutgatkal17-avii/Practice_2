
# ONLINE SHOPPING MANAGEMENT SYSTEM
# Using Encapsulation

class Shopping:

    def __init__(self, customer_name, product_name, price, quantity):

        self.__customer_name = customer_name
        self.__product_name = product_name
        self.__price = price
        self.__quantity = quantity

    # Getter methods

    def get_customer_name(self):
        return self.__customer_name

    def get_product_name(self):
        return self.__product_name

    def get_price(self):
        return self.__price

    def get_quantity(self):
        return self.__quantity

    # Setter method for customer name

    def set_customer_name(self, name):

        if name.strip() != "":
            self.__customer_name = name
            print("Customer name updated successfully!")
        else:
            print("Invalid customer name!")

    # Setter method for product price

    def set_price(self, new_price):

        if new_price > 0:
            self.__price = new_price
            print("Product price updated!")
        else:
            print("Price must be greater than zero!")

    # Setter method for quantity

    def set_quantity(self, new_quantity):

        if new_quantity > 0:
            self.__quantity = new_quantity
            print("Quantity updated successfully!")
        else:
            print("Invalid quantity!")

    # Calculate total amount

    def calculate_total(self):

        return self.__price * self.__quantity

    # Apply discount

    def apply_discount(self, discount):

        if 0 <= discount <= 50:

            total = self.calculate_total()

            discount_amount = total * discount / 100

            final_amount = total - discount_amount

            print("Discount Applied:", discount, "%")
            print("Discount Amount:", discount_amount)
            print("Final Amount:", final_amount)

        else:
            print("Invalid discount percentage!")

    # Display details

    def display_details(self):

        print("\n------ SHOPPING DETAILS ------")

        print("Customer Name:", self.__customer_name)
        print("Product Name:", self.__product_name)
        print("Product Price:", self.__price)
        print("Quantity:", self.__quantity)
        print("Total Amount:", self.calculate_total())


# Main Program

customer = Shopping("Avdhut", "Laptop", 65000, 1)

while True:

    print("\n===== ONLINE SHOPPING SYSTEM =====")

    print("1. Display Details")
    print("2. Update Customer Name")
    print("3. Update Product Price")
    print("4. Update Quantity")
    print("5. Calculate Total")
    print("6. Apply Discount")
    print("7. Exit")

    choice = int(input("\nEnter Your Choice: "))

    if choice == 1:

        customer.display_details()

    elif choice == 2:

        name = input("Enter New Customer Name: ")

        customer.set_customer_name(name)

    elif choice == 3:

        price = float(input("Enter New Price: "))

        customer.set_price(price)

    elif choice == 4:

        quantity = int(input("Enter New Quantity: "))

        customer.set_quantity(quantity)

    elif choice == 5:

        print("Total Amount:", customer.calculate_total())

    elif choice == 6:

        discount = float(input("Enter Discount Percentage: "))

        customer.apply_discount(discount)

    elif choice == 7:

        print("Thank You For Shopping!")

        break

    else:

        print("Invalid Choice!")

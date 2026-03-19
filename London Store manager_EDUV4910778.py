import sqlite3
import datetime
from abc import ABC, abstractmethod


# Database Connection

Database = "LondonStoreManger.db"   # Use the DB created in DB Browser
conn = sqlite3.connect(Database)
cursor = conn.cursor()


# Base Class

class PersonManager(ABC):
    def __init__(self, table_name):
        self.table_name = table_name

    @abstractmethod
    def insert_person(self, *args): pass

    @abstractmethod
    def remove_person(self, person_id): pass

    @abstractmethod
    def display_all(self): pass


# Employee Manager

class EmployeeManager(PersonManager):
    def __init__(self):
        super().__init__("employees")

    def insert_person(self, name, surname, cell, email):
        cursor.execute("INSERT INTO employees (name, surname, cell, email) VALUES (?, ?, ?, ?)",
                       (name, surname, cell, email))
        conn.commit()
        print("Employee added.")

    def remove_person(self, emp_id):
        cursor.execute("DELETE FROM employees WHERE id=?", (emp_id,))
        conn.commit()
        print("Employee removed.")

    def display_all(self):
        cursor.execute("SELECT * FROM employees")
        for row in cursor.fetchall():
            print(row)


# Customer Manager

class CustomerManager(PersonManager):
    def __init__(self):
        super().__init__("customers")

    def insert_person(self, name, surname, cell, email, billing_address):
        cursor.execute("INSERT INTO customers (name, surname, cell, email, billing_address) VALUES (?, ?, ?, ?, ?)",
                       (name, surname, cell, email, billing_address))
        conn.commit()
        print("Customer added.")

    def remove_person(self, cust_id):
        cursor.execute("DELETE FROM customers WHERE id=?", (cust_id,))
        conn.commit()
        print("Customer removed.")

    def display_all(self):
        cursor.execute("SELECT * FROM customers")
        for row in cursor.fetchall():
            print(row)


# Store Class

class Store:
    def add_product(self, name, price, quantity):
        cursor.execute("INSERT INTO products (name, price, quantity) VALUES (?, ?, ?)",
                       (name, price, quantity))
        conn.commit()
        print("Product added.")

    def update_product(self, prod_id, name=None, price=None, quantity=None):
        if name:
            cursor.execute("UPDATE products SET name=? WHERE id=?", (name, prod_id))
        if price is not None:
            cursor.execute("UPDATE products SET price=? WHERE id=?", (price, prod_id))
        if quantity is not None:
            cursor.execute("UPDATE products SET quantity=? WHERE id=?", (quantity, prod_id))
        conn.commit()
        print("Product updated.")

    def remove_product(self, prod_id):
        cursor.execute("DELETE FROM products WHERE id=?", (prod_id,))
        conn.commit()
        print("Product removed.")

    def display_products(self):
        cursor.execute("SELECT * FROM products")
        for row in cursor.fetchall():
            print(row)

    def sell_product(self, prod_id, quantity):
        cursor.execute("SELECT name, price, quantity FROM products WHERE id=?", (prod_id,))
        product = cursor.fetchone()
        if product:
            name, price, stock = product
            if stock >= quantity and stock > 0:
                total = price * quantity
                cursor.execute("UPDATE products SET quantity = quantity - ? WHERE id=?", (quantity, prod_id))
                cursor.execute("INSERT INTO sales (sale_date, product_name, quantity, total) VALUES (?, ?, ?, ?)",
                               (datetime.date.today().isoformat(), name, quantity, total))
                conn.commit()
                print(f"Sale successful! Total: {total}")
            else:
                print("Insufficient stock.")
        else:
            print("Product not found.")

    def display_sales(self):
        cursor.execute("SELECT * FROM sales")
        for row in cursor.fetchall():
            print(row)


# All menus

def employee_menu(emp_mgr):
    while True:
        print("\n1. Add an Employee\n2. Remove an Employee\n3. Display an Employee\n0. Return to main menu")
        sub = input("Select: ")
        match sub:
            case "1":
                emp_mgr.insert_person(input("Name: "), input("Surname: "), input("Cell: "), input("Email: "))
            case "2":
                emp_mgr.remove_person(int(input("Employee ID: ")))
            case "3":
                emp_mgr.display_all()
            case "0":
                return
            case _:
                print("Invalid employee option.")

def customer_menu(cust_mgr):
    while True:
        print("\n1. Add a Customer\n2. Remove a Customer\n3. Display a Customer\n0. Return to main menu")
        sub = input("Select: ")
        match sub:
            case "1":
                cust_mgr.insert_person(input("Name: "), input("Surname: "), input("Cell: "),
                                       input("Email: "), input("Billing Address: "))
            case "2":
                cust_mgr.remove_person(int(input("Customer ID: ")))
            case "3":
                cust_mgr.display_all()
            case "0":
                return
            case _:
                print("Invalid customer option.")

def product_menu(store):
    while True:
        print("\n1. Add Product\n2. Remove Product\n3. Update Product\n4. Display all Products\n5. Sell a Product\n0. Return to main menu")
        sub = input("Select: ")
        match sub:
            case "1":
                store.add_product(input("Name: "), float(input("Price: ")), int(input("Quantity: ")))
            case "2":
                store.remove_product(int(input("Product ID: ")))
            case "3":
                store.update_product(int(input("Product ID: ")),
                                     input("New Name: ") or None,
                                     float(input("New Price (blank=skip): ") or 0) or None,
                                     int(input("New Quantity (blank=skip): ") or -1) if input else None)
            case "4":
                store.display_products()
            case "5":
                store.sell_product(int(input("Product ID: ")), int(input("Quantity: ")))
            case "0":
                return
            case _:
                print("Invalid product option.")

def sales_menu(store):
    while True:
        print("\n1. Sell a Product\n2. Display all sales\n0. Return to main menu")
        sub = input("Select: ")
        match sub:
            case "1":
                store.sell_product(int(input("Product ID: ")), int(input("Quantity: ")))
            case "2":
                store.display_sales()
            case "0":
                return
            case _:
                print("Invalid sales option.")


# Main Menu

def main_menu():
    emp_mgr = EmployeeManager()
    cust_mgr = CustomerManager()
    store = Store()

    while True:
        print("\n**** Welcome to the Store Manager System ****")
        print()
        print("1. Employees\n2. Customers\n3. Products\n4. Sales\n0. Exit")
        choice = input("Select: ")

        match choice:
            case "1": employee_menu(emp_mgr)
            case "2": customer_menu(cust_mgr)
            case "3": product_menu(store)
            case "4": sales_menu(store)
            case "0":
                print("Goodbye!")
                conn.close()
                break
            case _:
                print("Invalid main menu option.")

if __name__ == "__main__":
    main_menu()
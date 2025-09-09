import matplotlib.pyplot as plt
import mysql.connector
from decimal import Decimal
class Product:
    def __init__(self,id,name,price,quantity,category):
        self.id = id
        self.name = name 
        self.price = price 
        self.quantity = quantity
        self.category = category
        
    def __str__(self):
        return f"{self.name}"
    
products = []

menu = [
    ("1","Add Product"),
    ("2","Show Product List"),
    ("3","Update Product"),
    ("4","Draw Product Quantity Chart"),
    ("5","Write list to file"),
    ("6","Database Connection"),
    ("7","Delete Product"),
    ("8","Exit")
]

def show_menu():
    print("=======Menu=======")
    for item in menu:
        print(item)
        
def add_product():
    try:
        id = input("ID: ")
        if any(product.id == id for product in products):
            print("This ID already exists!")
            return
        name = input("Name: ")
        price = Decimal(input("Price: "))
        quantity = int(input("Quantity: "))
        category = input("Category: ")
        product = Product(id,name,price,quantity,category)
        products.append(product)
    except Exception as e :
        print(f"Error: {e}")
        
def show_product():
    if not products:
        print("There are no products to display!")
    else:
        for product in products:
            print(product)
            
def update_product():
    update_id = input("Enter the ID to update: ")
    if not products:
        print("There are no products to update!")
    else:
        found = False
        for product in products:
            if update_id == product.id:
                new_name = input("Name ")
                new_price = Decimal(input("Price: "))
                new_quantity = int(input("Quantity: "))
                new_category = input("Category: ")
                
                if new_name:
                    product.name = new_name
                if new_price:
                    product.price = new_price
                if new_quantity:
                    product.quantity = new_quantity
                if new_category:
                    product.category = new_category
                    
                found = True 
                break
        if not found:
            print("Update Error! ")
            
def draw_chart():
    
    names = [f"{product.name}" for product in products]
    quantities = [int(product.quantity) for product in products]
    
    plt.bar(names,quantities)
    plt.title("Quantity of Product")
    plt.xlabel("Name")
    plt.ylabel("Quantity")
    plt.show()
    
def write_to_file():
    with open("product.txt","w",encoding="utf-8") as f :
        for product in products:
            f.write(product.__str__()+"\n")
    print("Write to file successfully!")

def database_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Password123",
            database="product_py_db"
        )
        cursor = conn.cursor()
        
        sql = "INSERT INTO products (id , name , price , quantity, category) VALUES (%s,%s,%s,%s,%s)"
        
        for product in products:
            val = (product.id, product.name,product.price,product.quantity,product.category)
            cursor.execute(sql,val)
            
        conn.commit()
        print("Save to Database Successfully!")
    except Exception as e :
        print(f"Database Error:{e}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()
        
def delete_product():
    delete_id = input("Enter the ID to Delete: ")
    if not products:
        print("There are no products to delete!")
    else:
        found = False
        for product in products:
            if delete_id == product.id:
                products.remove(product)
                print("Deleted Successfully!")
                found = True
                break
        if not found:
            print("Delete Error!")
def exit():
    print("Exit the program")
    return

while True:
    show_menu()
    choice = input("Enter your choice(1-8): ")
    if choice == "1":
        add_product()
    elif choice == "2":
        show_product()
    elif choice == "3":
        update_product()
    elif choice == "4":
        draw_chart()
    elif choice == "5":
        write_to_file()
    elif choice == "6":
        database_connection()
    elif choice == "7":
        delete_product()
    elif choice == "8":
        exit()
        
        
        

    
        
        
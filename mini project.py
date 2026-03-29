class Product:
    def __init__(self,id,name,price,rating):
        self.id = id
        self.name = name
        self.price = price
        self.rating = rating
        
class User:
    def __init__(self):
        self.products = []
        
    def add_product(self):
        id = int(input("Enter Product ID: "))
        
        for p in self.products:
            if p.id == id:
                print("Product with this ID is Already Exists")
                return
        name = input("Enter Product Name: ")
        price = int(input("Enter the Product Price: "))
        rating = float(input("Enter the Product Rating:"))
            
        product = Product(id,name,price,rating)
        self.products.append(product)
        print("Product Added Successfully..!!")
    
    def delete_product(self):
        if not self.products:
            print("No Products Avilabale..!!")
            return
        
        id = int(input("Enter Product ID: "))
        for p in self.products:
            if p.id == id:
                self.products.remove(p)
                print("Product is Deleted Successfully..!!")
                return
        print("Product With this ID Doesn't Exists..!!")
            
    def show_product(self):
        if not self.products:
            print("No Products Avilabale..!!")
            return
        print("| ID | NAME | PRICE | RATING |")
        print("-"*30)
        for p in self.products:
            print(f"| {p.id} | {p.name} | {p.price} | {p.rating} |")
                
    def search_product(self):
        if not self.products:
            print("No Products Avilabale..!!")
            return
        
        id = int(input("Enter Product ID: "))
        for p in self.products:
            if p.id == id:
                print("| ID | NAME | PRICE | RATING |")
                print("-"*30)
                print(f"| {p.id} | {p.name} | {p.price} | {p.rating} |")
                return
        print("Product With this ID Doesn't Exists..!!")
        
    def sort_price(self):
        if not self.products:
            print("No Products Avilabale..!!")
            return
        
        sorted_products = sorted(self.products,key = lambda product : product.price)
        print("\nProduct Prices are sorted from Low to high")
        print("| ID | NAME | PRICE | RATING |")
        print("-"*32)
        for p in sorted_products:
            print(f"| {p.id} | {p.name} | {p.price} | {p.rating} |")
            
    def sort_rating(self):
        if not self.products:
            print("No Products Avilabale..!!")
            return
        
        sorted_products = sorted(self.products,key = lambda product : product.rating)
        
        print("\nProduct Ratings are sorted from Low to high")
        print("| ID | NAME | PRICE | RATING |")
        print("-"*32)
        for p in sorted_products:
            print(f"| {p.id} | {p.name} | {p.price} | {p.rating} |")
        
user = User()
print("<--------------- PRODUCT MANAGEMENT SYSTEM --------------->")

while True:
    print("\n1 - Add Product")
    print("2 - Delete product")
    print("3 - Show Product")
    print("4 - Search Product")
    print("5 - Sort Product Price")
    print("6 - Sort Product Rating")
    print("7 - Exit Application")
    try:
        choice = int(input("Enter Your Choice: "))
    except ValueError:
        print("Invalid input! Enter numbers only.")
        continue
    
    match choice:
        case 1 : user.add_product()
        case 2 : user.delete_product() 
        case 3 : user.show_product()
        case 4 : user.search_product()
        case 5 : user.sort_price()
        case 6 : user.sort_rating()
        case 7 : 
            print("Thank You..!! Visit Again..!!")
            break
        case _ : 
            print("Invalid Choice..!! Try Agian..!!") 
class User:
    def __init__(self, name, phone, balans, types, password):
        self.name = name
        self.password = password
        self.phone = phone
        self.balans = balans
        self.type = types
        self.basket = []
        self.history = []

    def info(self):
        return f"name: {self.name} | phone: {self.phone} | balans: {self.balans} | type: {self.type}"

    def view_products(self):
        count = 0
        for item in self.basket:
            count +=1
            print(f"{count}. {item.info()}")

    def view_history(self):
        count = 0
        for item in self.history:
            count +=1
            print(f"{count}. {item.info()}")


    def new_quantity_basket(self, title, price):
        for item in self.basket:
            if item.title == title and (item.price/item.quantity) == price:
                return item.quantity








user1 = User("0",998772221133,0,"admin","0")
user2 = User("1",998772221133,90000,"user","1")
user3 = User("2",998772221133,20000,"user","2")
user_baza = [user1,user3,user2]





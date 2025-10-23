class Products:
    def __init__(self, title, price, quantity):
        self.title = title
        self.price = price
        self.quantity = quantity

    def info(self):
        return f"title: {self.title} | price: {self.price} so'm| quantity: {self.quantity} kg"





p1 = Products("olma",100,100)
p2 = Products("anor",100,100)
p3 = Products("nok",100,100)
p4 = Products("bihi",100,100)
product_data = [p3,p1,p2,p4]


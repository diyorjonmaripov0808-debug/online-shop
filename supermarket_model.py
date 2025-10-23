from users_model_imtihon import User, user_baza
from products_model_imtihon import Products, product_data


def safe_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("iltimos son kiriting!")


def safe_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("iltimos son kiriting!")


class Shop:
    def __init__(self, title):
        self.title = title
        self.baza = []
        self.users = []
        self.balans = 0
        self.history = []

    def add_product(self):
        title = input("title: ")
        price = safe_float("price: ")
        quantity = safe_int("quantity: ")
        p = Products(title, price, quantity)
        self.baza.append(p)

    def view_products(self):
        count = 0
        for item in self.baza:
            count += 1
            print(f"{count}. {item.info()}")

    def login(self):
        username = input("username: ")
        password = input("password: ")
        user = User(username, None, None, False, password)
        for item in self.users:
            if item.name == username and item.password == password:
                return item
        return user

    def new_quantity_baza(self, title, price):
        for item in self.baza:
            if item.title == title and item.price == price:
                return item.quantity

    def add(self):
        print("\n====== ADD PRODUCTS ======")
        print("iltimos kichik harflarda yozing:")
        title = input("title: ")
        price = safe_float("price: ")
        quantity = safe_int("quantity: ")

        for item in self.baza:
            if item.title == title and item.price == price:
                item.quantity += quantity
                print("bunday product borligi uchun product miqdori kiritilgan miqdorga oshdi!")
                return

        new_product = Products(title, price, quantity)
        self.baza.append(new_product)
        print("kiritilgan product muaffaqiyatli qo'shildi!")

    def update(self):
        self.view_products()
        index = safe_int("o'zgartirmoqchi bo'lgan productning tartib raqamini kiriting: ")
        if 0 < index <= len(self.baza):
            while True:
                print("\n====== UPDATE PRODUCTS ======")
                print("1. update_title")
                print("2. update_price")
                print("3. update_quantity")
                print("4. exit")
                kod = input("\nbuyruqning tartib raqamini kiriting: ")
                if kod == "1":
                    new_title = input("new_title: ")
                    self.baza[index - 1].title = new_title
                elif kod == "2":
                    new_price = safe_float("new_price: ")
                    self.baza[index - 1].price = new_price
                elif kod == "3":
                    new_quantity = safe_int("new_quantity: ")
                    self.baza[index - 1].quantity = new_quantity
                elif kod == "4":
                    print("exit")
                    break
                else:
                    print("bunday buyruq mavjud emas")
        else:
            print("xato tartib raqami kiritildi!")

    def remove(self):
        self.view_products()
        index = safe_int("o'chirmoqchi bo'lgan mahsulotingizning tartib raqamini kiriting: ")
        if 0 < index <= len(self.baza):
            deleted = self.baza.pop(index - 1)
            print(f"{deleted.title} muvaffaqiyatli o'chirildi!")
        else:
            print("xato tartib raqami kiritildi!")

    def balans_shop(self):
        while True:
            print(" ============ balans ===========")
            print(f"\n {self.balans} so'm")
            print("\n =================================")
            print("\n0. chiqish")
            id = input("1.balansga pul qo'shish \n2.balansdan pul yechish\n\nindex: ")
            if id == "0":
                break
            elif id == "1":
                pul = safe_int("\nmiqdorini kiriting: ")
                self.balans += pul
                print("\nbalansga pul qo'shildi!\n")
            elif id == "2":
                pul = safe_int("\nmiqdorini kiriting: ")
                if pul > self.balans:
                    print("\nbalans miqdori yetarli emas!\n")
                else:
                    self.balans -= pul
                    print("\nbalansdan pul yechildi\n")
            else:
                print("\nbunday tartib raqami mavjud emas!\n")

    def shop_history(self):
        print("\n====== sotib olingan maxsulotlar rio'yhati  ======")
        if not self.history:
            print("hali hech kim xarid qilmagan")
        else:
            for i, item in enumerate(self.history, start=1):
                print(f"{i}. {item.info()}")


shop = Shop("shop")
shop.users = user_baza
shop.baza = product_data


def purchase_manageer(u: User, s: Shop):
    while True:
        print("\n ============ savatcha ===========")
        u.view_products()
        print("\n =================================")
        moneys = 0
        for item in u.basket:
            moneys += item.price
        print(f"umumiy maxsulotlarning narxi: {moneys} so'm")
        print("\n =================================")
        print("\n0. chiqish")
        id = input("1. maxsulotlarni sotib olish \n\nindex: ")
        if id == "0":
            break
        elif id == "1":
            print(moneys)
            if u.balans >= moneys:
                u.balans -= moneys
                s.balans += moneys
                for j in u.basket[:]:
                    for i in s.baza:
                        if i.title == j.title and i.price == j.price / j.quantity:
                            i.quantity -= j.quantity
                            u.history.append(j)
                            s.history.append(j)
                            u.basket.remove(j)
                print("\nxaridingiz uchun tashakkur!\n")
                break
            else:
                print("\nbalansingiz miqdori yetarli emas\n")
        break


def balans_user(u: User):
    if u.balans:
        while True:
            print(" ============ balans ===========")
            print(f"\n {u.balans} so'm")
            print("\n =================================")
            print("\n0. chiqish")
            id = input("1.balansga pul qo'shish \n2.balansdan pul yechish\n\nindex: ")
            if id == "0":
                break
            elif id == "1":
                pul = safe_int("\nmiqdorini kiriting: ")
                u.balans += pul
                print("\nbalansga pul qo'shildi!\n")
            elif id == "2":
                pul = safe_int("\nmiqdorini kiriting: ")
                if pul > u.balans:
                    print("\nbalans miqdori yetarli emas!\n")
                else:
                    u.balans -= pul
                    print("\nbalansdan pul yechildi\n")
            else:
                print("\nbunday tartib raqami mavjud emas!\n")
    else:
        print("\nbalans mavjud emas!\n")


def historiy_user(u: User):
    if u.history:
        while True:
            print("\n0. chiqish")
            print(" ============ historiy ===========")
            u.view_history()
            print("\n =================================")
            print()
            id = input("index: ")
            if id == "0":
                break
            else:
                print("bunday tartib raqami mavjud emas!")
    else:
        print("\nsotib olingan maxsulotlar mavjud emas!")


def product_manager(u: User, s: Shop):
    if u.basket:
        while True:
            print("\n ============ savatcha ===========")
            u.view_products()
            print("\n =================================")
            print("\n0. chiqish")
            id = input(
                "1. maxsulot miqdorini tahrirlash \n2. maxsulotni o'chirish \n3. maxsulotlarni sotib olish \n\nbuyruq raqamini kiriting: ")
            if id == "0":
                break
            elif id == "1":
                while True:
                    print("\n0. chiqish")
                    print("============ savatcha ===========")
                    u.view_products()
                    print("\n =================================")
                    index = safe_int("\nindex: ")
                    if index == 0:
                        break

                    if index <= len(u.basket):
                        print("\n0. chiqish")
                        print(" ============================")
                        print(f"{u.basket[index - 1].title}")
                        item = s.new_quantity_baza(
                            str(u.basket[index - 1].title),
                            int(int(u.basket[index - 1].price) / int(u.basket[index - 1].quantity)))
                        while True:
                            new_quantity = safe_int("quantity: ")
                            if new_quantity == 0:
                                break
                            if new_quantity <= item:
                                new_price = int(((u.basket[index - 1].price) * (new_quantity)) /
                                                (u.basket[index - 1].quantity))
                                u.basket[index - 1].quantity = new_quantity
                                u.basket[index - 1].price = new_price
                                print("maxsulot miqdori o'zgartirildi")
                                break
                            else:
                                print(f"magazinda ushbu maxsulotning miqdori: {s.baza[index - 1].quantity} kg")
                                print("sizdan magazindagi bor miqdordan kiritishingizni so'raymiz ")
                    else:
                        print("bunday tartib raqami yo'q")

            elif id == "2":
                while True:
                    print("\n0. chiqish")
                    print(" ============================")
                    u.view_products()
                    index = safe_int("\nindex: ")
                    if index == 0:
                        break
                    if index <= len(u.basket):
                        u.basket.pop(index - 1)
                        print("maxsulot o'chirildi")
                    else:
                        print("bunday tartib raqami yo'q")

            elif id == "3":
                purchase_manageer(u, s)
                break
            else:
                print("bunday tartib raqami yo'q")
    else:
        print("\nkarzinkada maxsulot yo'q")


def user_manager(u: User, s: Shop):
    while True:
        kod = input(
            "\n0. chiqish\n1. maxsulotni ko'rish \n2. savatni ko'rish \n3. balansni ko'rish\n4. haridlar tarixi\n\nbuyruq raqamini kiriting: ")
        if kod == "0":
            break
        elif kod == "1":
            while True:
                print("\n0. chiqish")
                print(" ============ products ===========")
                s.view_products()
                print("\n ============ ======== ===========")
                index = safe_int("\nindex: ")

                if 0 < index <= len(s.baza):
                    print("\n0. chiqish")
                    print(" ============================")
                    print(f"{s.baza[index - 1].title}")
                    for item in u.basket:
                        if item.title == s.baza[index - 1].title and (item.price / item.quantity) == s.baza[
                            index - 1].price:
                            quantity = u.new_quantity_basket(s.baza[index - 1].title, s.baza[index - 1].price)
                            while True:
                                new_quantity = safe_int("quantity: ")
                                if new_quantity == 0:
                                    break
                                if new_quantity + quantity <= s.baza[index - 1].quantity:
                                    item.quantity += new_quantity
                                    item.price = item.quantity * s.baza[index - 1].price
                                    print(
                                        "\nbunday maxsulot savatchada borligi sababli maxsulot miqdori siz kirgizgan miqdorga oshdi!\n")
                                    break
                                else:
                                    print(f"magazinda ushbu maxsulotning miqdori: {s.baza[index - 1].quantity} kg")
                                    print(
                                        f"ushbu maxsulot savatchada {quantity}kg, siz kirgizgan miqdor {new_quantity} kg. {quantity}+{new_quantity} > {s.baza[index - 1].quantity} ")
                                    print("sizdan magazindagi bor miqdordan kiritishingizni so'raymiz ")
                                    continue
                            break

                    else:
                        while True:
                            new_quantity = safe_int("new_quantity: ")
                            if new_quantity == 0:
                                break
                            if new_quantity <= s.baza[index - 1].quantity:
                                p1 = s.baza[index - 1]
                                p2 = Products(p1.title, p1.price * new_quantity, new_quantity)
                                u.basket.append(p2)
                                print("\nmaxsulot savatchaga qo'shildi\n")
                                break
                            else:
                                print(f"magazinda ushbu maxsulotning miqdori: {s.baza[index - 1].quantity} kg")
                                print("sizdan magazindagi bor miqdordan kiritishingizni so'raymiz ")
                elif index == 0:
                    break
                else:
                    print("bunday tartib raqam yo'q")
                    continue
        elif kod == "2":
            product_manager(u, s)
        elif kod == "3":
            balans_user(u)
        elif kod == "4":
            historiy_user(u)
        else:
            print("bunday tartib raqami yo'q")


def admin_manager(s: Shop):
    while True:
        print("\n====== PRODUCT MENU ======")
        print("1. show_products")
        print("2. add_products")
        print("3. update_products")
        print("4. remove_products")
        print("5. view_balans")
        print("6. shop_history")
        print("7. exit")
        kod = input("\nbuyruqning tartib raqamini kiriting: ")

        if kod == "1":
            s.view_products()
        elif kod == "2":
            s.add()
        elif kod == "3":
            s.update()
        elif kod == "4":
            s.remove()
        elif kod == "5":
            s.balans_shop()
        elif kod == "6":
            s.shop_history()
        elif kod == "7":
            break
        else:
            print("bunday buyruq yo'q")


def shop_manager(s: Shop):
    while True:
        kod = input("1. login\n2. exit: ")
        if kod == "1":
            user = s.login()
            if user.type == "admin":
                admin_manager(s)
                pass
            elif user.type == "user":
                user_manager(user, s)
            else:
                print("login yoki password xato")
        elif kod == "2":
            break
        else:
            print("bunday buyruq mavjud emas")

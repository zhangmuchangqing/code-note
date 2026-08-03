# class car :
#     def __init__(self,brand,model,year):
#         self.brand = brand
#         self.model = model
#         self.year = year
        
#     def charge(self):
#         print("充电中充电中")
    
# class bus(car):
#     def charge(self):
#       super().charge(self)
#       print("充电完成")
# if __name__ == "__main__":
#     a = bus("奔驰","奔驰S类",2023)
#     a.charge()
# 案例代码
# 利用面向对象构建图书管理系统
# 会员类（两类会员：普通会员和vip会员）
class member:
    # 会员类（两类会员：普通会员和vip会员）
    def __init__(self,name,phone,type):
        self.name = name
        self.phone = phone
        self.balance = 0
        self.books = []
        self.sales = 0
        self.reviews = []

class vip(member):
    def __init__(self,name,phone):
        super().__init__(name,phone,"vip")
        self.discount = 0.8
class normal(member):
    def __init__(self,name,phone):
        super().__init__(name,phone,"normal")
        self.discount = 1.0 
        self.type = "normal"

class librarysystem:
    # 图书管理系统类
    def __init__(self):
        self.members = []
        self.books = []
        self.sales = 0
        self.reviews = []



# 图书类
class book:
    def __init__(self,title,author,price):
        self.title = title
        self.author = author
        self.price = price
        self.stock = 0
        self.sales = 0
        self.reviews = []
    # 借书
    def borrow(self,quantity):
        self.sales += quantity
        self.stock -= quantity      
        return True
    # 还书
    def return_book(self,quantity):
        self.sales -= quantity
        self.stock += quantity      
        return True
    
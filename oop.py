class Dog:
    legs = 4
    def __init__(self, color):
        self.color = color
        
    def bark(self):
        print(f"{self.color} dog can barking!")   

# red_dog = Dog("red")
# black_dog = Dog("black")

# print("Red dog color:", red_dog.color)
# print("Black dog color:", black_dog.color)

# red_dog.bark()
# black_dog.bark()

# print("red dog legs:", red_dog.legs)
# print("black dog legs:", black_dog.legs)


# class Counter:
#     def __init__(self):
#         self.count = 0
    
#     def increment(self):
#         self.count += 1  # self.count refers to this instance's count
    
#     def get_count(self):
#         return self.count

# c1 = Counter()
# c2 = Counter()

# c1.increment()
# c1.increment()
# c2.increment()

# print(c1.get_count())  # 2
# print(c2.get_count())  # 1


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner          # Public
        self._account_id = "12345"  # Protected (convention)
        self.__balance = balance     # Private (name mangled)
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            return True
        return False
    
    def get_balance(self):
        return self.__balance

account = BankAccount("Alice", 1000)

# Public access
# print(account.owner)  # Alice

# Protected access (still accessible, but discouraged)
# print(account._account_id)  # 12345

# # Private access (not directly accessible)
# print(account.__balance)  # AttributeError!

# Use public methods instead
print(account.get_balance())  # 1000
account.deposit(500)
print(account.get_balance())  # 1500

# # Name mangling reveals the private attribute (don't do this!)
# print(account._BankAccount__balance)  # 1500
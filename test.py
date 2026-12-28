class Animal: #父类，基类
    def __init__(self):
       self.name = "Animal"
       self.num = 3
    def say(self):
        print("The animal say 'it is Animal'")

class Cat(Animal): #子类，派生类
    def __init__(self):
        super().__init__()
        self.name = "Cat"
    def say(self):
        print("The animal say 'it is Cat'")

if __name__ == "__main__":
    cat = Cat()
    cat.say()
    print(cat.num)
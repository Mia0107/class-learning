class Animal:
    def __init__(self, name):
       self.name = name
    def say(self):
        print(f"The animal say 'it is {self.name}'")

if __name__ == "__main__":
    cat = Animal("cat")
    cat.say()
class StringHandler:
    def __init__(self):
        self.s = ""

    def getString(self):
        self.s = input("Enter a string: ")

    def printString(self):
        print(self.s.upper())


if __name__ == "__main__":
    obj = StringHandler()
    obj.getString()
    obj.printString()

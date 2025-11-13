class myfirstclass:
    def __init__(self,a=0,b=0):
        self.a=a
        self.b=b
    def add(self):
        print(f"Addition of {self.a} and {self.b} = {self.a+self.b}")
    def sub(self):
        print(f"Subtraction of {self.a} and {self.b} = {self.a-self.b}")
    def mul(self):
        print(f"Subtraction of {self.a} and {self.b} = {self.a*self.b}")
    def div(self):
        print(f"Division of {self.a} and {self.b} = {self.a/self.b}")
add=myfirstclass(10,20)
add.add()
add.sub()
add.mul()
add.div()

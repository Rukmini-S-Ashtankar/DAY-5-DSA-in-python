# Tower of Hanoi
import time
class Tower:
    def __init__(self):
        print("WELCOME TO TOWEER OF HANOI GAME")
        print()
        print("Given Problem       A = [3,2,1]      B = []       C = []    ")
        print()
        print("Expected Output    A = []          B = []          C = [3,2,1]")
        self.A = []
        self.B = []
        self.C = []

    def tower(self,item):    #item = 3
        self.A.append(item)
        time.sleep(3)
        print("A=", self.A)
        print("Items in Tower A\n")

    def pass1(self):
        self.temp = self.A.pop(2) #A=[3,2]
        self.C.append(self.temp)    #C=[1] => temp = 1
        time.sleep(3)
        print("A=",self.A    , "   ",     "B=",self.B      ,"   ", "C=",self.C)
        print("Pass One Completed================\n")

    def pass2(self):
        self.temp = self.A.pop(1)   #A = [3]
        self.B.append(self.temp)   # B = [2] => temp = 2
        time.sleep(3)
        print("A=",self.A       ,"   ",   "B=",self.B     ,"   ","C=",self.C)
        print("Pass TWo Completed================\n")

    def pass3(self):
        self.temp = self.C.pop(3)    #A = [0]
        self.B.append(self.temp)
        time.sleep(3)
        print("A=",self.A       ,"   ",   "B=",self.B     ,"   ","C=",self.C)
        print("Pass Three Completed================\n")

    def pass4(self):
        self.temp = self.A.pop(3)
        self.C.append(self.temp)
        time.sleep(3)
        print("A=",self.A       ,"   ",   "B=",self.B     ,"   ","C=",self.C)
        print("Pass TWo Completed================\n")

    def pass5(self):
        self.temp = self.B.pop(2)
        self.C.append(self.temp)
        time.sleep(3)
        print("A=",self.A       ,"   ",   "B=",self.B     ,"   ","C=",self.C)
        print("Pass TWo Completed================\n")

    def pass6(self):
    

          

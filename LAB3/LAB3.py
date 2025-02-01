if __name__ == "__main__":
        #!/usr/bin/env python
    # coding: utf-8

    # CLASSES

    # In[11]:


    class myClass():
        def __init__(self,myStr):
            self.myStr = myStr
        def getString(self):
            self.myStr = input("Enter a string :")
        def printString(self):
            print(self.myStr)
    obj = myClass("Hello")
    obj.printString()
    obj.getString()
    obj.printString()
            


    # In[31]:


    class Shape():
        def __init__(self,area = 0):
            self.area = area
        def Area(self):
            print(self.area)
    class Square(Shape):
        def __init__(self,length = 0):
            super().__init__(length*length)
            self.length = length
    sh = Shape()
    sh.Area()
    sq = Square(2)
    sq.Area()
    sq = Square()
    sq.Area()


    # In[35]:


    class Shape():
        def __init__(self,area = 0):
            self.area = area
        def Area(self):
            print(self.area)
    class Rectangle(Shape):
        def __init__(self,length, width):
            super().__init__(length*width)
            self.length = length
            self.width = width
    rec = Rectangle(3,2)
    rec.Area()


    # In[57]:


    import math

    class Point():
        def __init__(self,x,y):
            self.x = x
            self.y = y
        def Show(self):
            print(f"x coordinate :{self.x} \n y coordinate :{self.y}")
        def Move(self):
            self.x = int(input("Enter new X coordinate:"))
            self.y = int(input("Enter new Y coordinate:"))
        def Dist(self,Point):
            print(math.sqrt(pow(abs(self.x - Point.x),2)+pow(abs(self.y - Point.y),2)))
    p1 = Point(1,2)
    p2 = Point(3,4)
    p1.Show()
    p1.Dist(p2)
    p1.Move()
    p1.Dist(p2)


    # In[80]:


    class Account():
        def __init__(self,owner,balance):
            self.owner = owner
            self.balance = balance
        def deposit(self,money):
            if(money<0):
                print("You cannot deposit negative money")
                return
            self.balance += money
        def withDraw(self,money):
            if((self.balance - money) < 0):
                print("You cannot get this amount of money")
                return
            self.balance -= money
        def ShowMoney(self):
            print(self.balance)
    a = Account("Artem" , 500)
    a.ShowMoney()
    a.deposit(200)
    a.ShowMoney()
    a.withDraw(700)
    a.ShowMoney()
    a.withDraw(1)
    a.ShowMoney()


    # In[78]:


    nums = [5, 12, 17, 18, 24, 32]

    def IsPrime(x):
        count = 0
        for i in range(2,int(x/2)):
            if(x%i == 0):
                count+=1
        if(count > 0):
            return True
        return False
    notPrime = filter(IsPrime,nums)
    for x in notPrime:
        print(x)


    # FUNCTIONS1

    # In[3]:


    def ToOunces(gram):
        return 28.3495231 * gram
    gram = int(input("Enter grams:"))
    print(f"{gram} grams is equal to {ToOunces(gram)} ounces")


    # In[7]:


    def ToCelcius(far):
        return (5/9)*(far-32)
    far = int(input("Enter fahrenehit:"))
    print(f"{far} fahrenheit is equal to {ToCelcius(far)} celcius")


    # In[9]:


    def Puzzle(numheads,numlegs):
        for i  in range(1,36):
            if((numheads-i)*4 + i*2) == numlegs:
                return f"We have {numheads-i} rabbits and {i} chickens"
    print(Puzzle(35,94))


    # In[35]:


    def filter_prime(A):
        onlP = []
        for i in A:
            count = 0
            for x in range(2,int(i/2)+1):
                if(i%x == 0):
                    count+=1
            if(count>0 or i == 1):
                continue
            else:
                onlP.append(i)
        return onlP
    A = [1,2,3,4,5,6,7,8,9,10,25,27,31,37,47,43,55,68,100,136]
    B = filter_prime(A)
    print(B)


    # In[ ]:





    # In[44]:


    def Rev(yourStr):
        A = yourStr.split(" ")
        A.reverse()
        return " ".join(A)
    myStr = "We are ready"
    print(Rev(myStr))


    # In[52]:


    def has_33(nums):
        last = nums[0]
        for i in nums:
            if(last == 3 and i == 3):
                return True
            last = i
        return False
    print(has_33([1,3,3]))
    print(has_33([1,3,1,3]))
    print(has_33([3,1,3]))


    # In[66]:


    def spy_game(nums):
        numsS = ""
        for x in nums:
            if x == 7 or x == 0:
                numsS += str(x)
        if(numsS.find("007") != -1):
            return True
        return False
    print(spy_game([1,2,4,0,0,7,5]))
    print(spy_game([1,0,2,4,0,5,7]))
    print(spy_game([1,7,2,0,4,5,0]))


    # In[70]:


    import math
    def Volume(r):
        return (4/3) * pow(r,3) * math.pi
    print(Volume(3))


    # In[72]:


    def NoDuplicates(A):
        B = []
        for x in A:
            if x in B:
                continue
            B.append(x)
        return B
    A = [1,1,3,4,5,6,7,2,3,4,9,1000,4,5,8]
    print(NoDuplicates(A))


    # In[ ]:





    # In[86]:


    def IsPal(yourStr):
        if(yourStr[::-1] == yourStr):
            return True
        return False
    myStr = "madam"
    print(IsPal(myStr))


    # In[88]:


    def histogram(ints):
        for x in ints:
            for i in range(x):
                print("*",end="")
            print()
    ints = [4,9,7]
    histogram(ints)


    # In[100]:


    import random

    ourInt = random.randint(1,21)
    name = input("What is your name?")
    c= 0
    print(f"Well, {name}, I am thinking of")
    while True:
        try:
            guess = int(input("Take a guess."))
        except:
            print("Enter the NUMBER!!!!")
            continue
        c+=1
        if(guess > ourInt):
            print("Your guess is too high")
        elif(guess < ourInt):
            print("Your guess is too low")
        else:
            print(f"Good job, {name}! You guessed my number in {c} guess")
            break
def histogram(ints):
        for x in ints:
            for i in range(x):
                print("*",end="")
            print()
#global and local variables
#first case of global variable
'''a=3
def check():
    print("inside the value is ",a)
check()
print("outside value is",a)'''

#second case of global variable
'''a=2
def check():
    a=5
    a-=a**2
    print("inside value is",a)
check1()'''

#third case both global and local variable
'''a=4
b=9
def check2():
    a=3
    print("inside value is",a)
    a=10
    print("update value is",a+5)
    b=12#local variable
    b=b+a
    print("value of b is",b)
check2()
print("a value is",a)
print("b value is",b)'''

#final case of both global and local variable
'''a=4
def final()
    global a,b
    print("inside value is",a)
    a=5
    print("updated value is",a)
    #global b
    b=13
    b=b+a
    print("b value is",b)
final()
print("a value of a is",a)
print("b value of b is",b)'''

#generators
#a=[expr for var in collection/range]
'''a=[i for i in range(16)]
print(a)
print(type(a))'''

'''a=(i for i in range(16))
print(a)
print(*a)
print(type(a))'''

'''a,b=[int(x) for x in input("enter the values")
     .split(",")]
def data(a,b):
    while a<b:
        #yield a
        a=a+1
        yield a
print(data(a,b))'''

'''a,b=[int(x) for x in input("enter the values")
     .split(",")]
def data(a,b):
    while a<b:
        a=a+1
        return a
print(data(a,b))'''

#yield v/s return
def mygen():
   #return "python"
   #return "java"
   #return "c"
   return "python","java","c"
print(*mygen())

def mygen():
    yield"vij"
    yield"hyd"
    yield"vzg"
print(*mygen())

#next()
d=mygen()
print(next(d))
print(next(d))
print(next(d))
print(next(d))
      




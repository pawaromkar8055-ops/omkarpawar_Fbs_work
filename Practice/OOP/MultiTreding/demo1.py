# without using class 
from time import sleep
from threading import Thread #inbild
def fun1():
    for i in range(5):
        print("sumit")
        sleep(1)
def fun2():
    for i in range(5):
        print("vaaaaa")
        sleep(1)
        
t1=Thread(target=fun1) # object of thread class 
t2=Thread(target=fun2) # target is parameter and in it give function name and not functioin call
 
t1.start() # it invoke the program 
t2.start() # it give call to run  # it helps to executed the therad completely

t1.join() # helps to execute p
t2.join() #It makes the calling thread wait until the specified thread finishes

print("I am in MI")

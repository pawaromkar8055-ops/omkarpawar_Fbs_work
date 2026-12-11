# for i in range(65,69):
#     for  j in range(65,69):
#         print(chr(i), end=' ')
#         #print(chr(j), end=' ')
#     print()   


# count=1
# for i in range(1,5):
#     for j in range(1,4):
#         print(count, end="  ")
#         count+=1    
#     print()    


for i in range (1,6):
    for j in range(1,6):
        if   j%2==0:
            print('$',end=" ")
        elif(j==1 or i==1 or i==j):    
            print('$', end =" ")
        else:
            print('*', end=" ") 
    print()           
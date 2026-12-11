#p1
# for i in range(1,6):
#     for j in range(1, 6-i):
#         print(' ', end=' ')
        
#     for i in range(1, i+1 ):
#         print('*', end=' ')
#     print()


#p2
# for i in range(1,6):
#     for j in range(1, 6-i):
#         print(' ', end=' ')
        
#     for i in range(1, i+1 ):
#         print('*  ', end=' ')
#     print()


#p3 way 1
# for i in range(1,6):
#     for j in range(6 - i):
#         print(' ', end=' ')
        
#     for j in range(1, i*2 ):
#         print(j, end=' ')
     
#     for j in range(1, i):
#         print('j', end=' ')   
        
#     print()
    
    
#p4 way 2
for i in range(1,6):
    k=1
    for j in range(6 - i):
        print(' ', end=' ')
        
    for j in range(1, i+1 ):
        print(k, end=' ')
        k+=1
     
    for j in range(1, i):
        print(k, end=' ')   
        k+=1
        
    print()    

# k=7
# for i in range(1, 6):
    # for j in range (1, i + 1):
    #     print('*', end=' ')
        
    # for j in range(1, k + 1):
    #     print(' ', end=' ')
    #     k -= 2
     
    # for j in range(1, i + 1):
    #     if( i!= 5 or j!= 5):
    #      print('*', end=' ')   
        
        
    # print()    
    
    
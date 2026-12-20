#1.Direct import
# import Mypack.abc
# import Mypack.xyz
# Mypack.abc.greet()
# a=Mypack.xyz.inmame
# print(a)

#2. from packagename.module import members
# from Mypack.abc import greet

# greet()

# #3. from packagename.moduole import members
# from Mypack.abc import greet
# from Mypack.xyz import  greet1,iname
# greet()
# print(iname)
# greet1()

# 4. from packagename.moduole import all(*) members
# from Mypack.abc import greet
# from Mypack.xyz import *
# greet()
# print(iname)
# greet1()

#5. import packagename.module as alias
# import Mypack.abc as a
# import Mypack.xyz as b
# print(a.iname())
# a.greet()
# a.greet1()
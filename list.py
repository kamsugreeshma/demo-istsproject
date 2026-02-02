""" 1 write a python program  to creat a list and assess the list and indicate the type
 of a list and access the perticular element in a list"""

# list=[23,56.3,22+3j,"hello",[1,2,3]]
# print(list)
# print(type(list))
# print(list[3])
# print(list[3][3])

"""creat a list and apply its mutability"""

# list=[23,56.3,22+3j,"hello",[1,2,3]]
# list[3]="greeshma"
# print(list)

"""most repeated element  5-01-26"""
# a=list(map(int,input().split()))
# max=0
# int=0
# for i in a:
#     if(a.count(i)>int):
#         int=a.count(i)
#         max=i
# print(max)        

# n=int(input())
# if n>0
#  print("+ve")
# elif n<0
#  print("-ve")
# else :
#  print("0")  

"""6-1-26"""

# a=10
# b=20
# if(a==b or a>=b):
#     print("a is greater then b")
# else:
#      print("a is smaller then b")   

"""membership operation""" 

# a=["a","b","c","d"]
# print("a" in a)
# print("e" in a)
# print("b" not in a)
# print("f" not in a)

"""identity"""

# x=[1,2,3]
# y=[4,5,6]
# z=x
# print(x is z)
# print(y is z)
# print(x is  not y)

'''calculation using if and elif and else 7=1-26'''

# a=int(input())
# b=int(input())
# ope=input()
# if(ope=="+"):
#     print(a+b)
# elif(ope=="-"):
#     print(a-b)
# elif(ope=="*"):
#     print(a*b) 
# elif(ope=="%"):
#     print(a%b) 
# elif(ope=="/"):
#     print(a/b) 
# elif(ope=="**"):
#     print(a**b)
# elif(ope=="//"):
#     print(a//b)  
# else:
#     print("invalid ope")          

'''logical operator'''
'''(&) AND'''
# a=5
# b=10
# print(a&b)
'''or(|)'''
# a=5
# b=10
# print(a|b)
'''xor(^)'''
# a=15
# b=18
# print(a^b)
'''rightshift(>>)'''
# a=20
# print(a>>1)
# a=20
# print(a>>2)
'''rightshift(>>)'''
# a=20
# print(a<<1)
# a=20
# print(a<<2)
'''using range right-angled triangle pattern'''

# n=int(input())
# for i in range(1,n+1): #start, stop
#     print(i*"#")

# n=int(input())
# for i in range(n):
#     print((n-i)*"#")

n=int(input())
for i in range(0,n+1,2):
    print(n)



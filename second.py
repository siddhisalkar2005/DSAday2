#use class for type check
# math = 50
# name = "prashat"
# pi = 3.14
# result = True
# print(type(math))
# print(type(name))
# print(type(pi))
# print(type(result))

#used id function
# math = 50
# name = "siddhi"
# pi = 3.14
# print(id(math))
# print(id(name))
# print(id(pi))

# math = 50 #in that check the same memory address depends on assign value becu all data type are immutable
# chem = 50
# phy = 50
# print(id(math))
# print(id(chem))
# print(id(phy))

# [1,2,3],
# [4,5,6],
# [7,8,9]

# #list[row][col]
#type casting
# print(2+2)
# print("2"+"2")
# val1 =int(input("enter value os val1:"))
# val2 =int(input("enter value os val2:"))
# print(val1+val2)

#now check all posible conversion
# print(int(3.14))
# #print(int(10+5j)) # not possible complex
# print(int(True))
# print(int(False))
#print(int(4.22))
#print(int("4"))

# #checking for float

# print(float(3))
# #print(float(5+5j)) #not possible
# print(float(True))
# print(float(False))
# print(float(4.22))
# print(float("3"))

#use for complex
# print(complex(3))
# print(complex(12.5))
# print(complex(True))
# print(complex(False))
# print(complex("5"))
# print(complex("5.6"))
# #print(complex("name")) #it is not use for string 
# print(complex(5,-3))
# print(complex(True,False))

#boool
# print(bool())
# print(bool(0))
# print(bool(15))
# print(bool(3.14))
# print(bool(0.0))
# print(bool(1+2j))
# print(bool(0+0j))
# print(bool(-1))
# print(bool(True))
# print(bool(False))

#algorithm
# val1=int(input("enter value of val1 :"))
# val2=int(input("enter value of val2:"))
# print("before swapping val1 =",val1,"val2 = ",val2)
# temp = val1 #tem = 100
# val2 = val1 # val2 = 100
# val2 = temp #temp=100
# print("after swapping val1 =",val1,"val2 = ",val2)


# p1 = int(input("enter marks of p1:"))
# p2 = int(input("enter marks of p2:"))

# p3 = int(input("enter marks of p3:"))
# total = p1+p2+p3
# precentage = total/3.
# print("total=total/3")
# print(precentage)
# p_amount = int(input("enter principla ammount:"))
# roi=int(input("enter Rate of interset:"))

# h=int(input("enter value of h:"))
# inch=h*12
# cm= inch*2.54
# print(inch)
# print(cm)

# num = 123
# a=num%10
# num=num//10
# b=num%10
# c=num//10
# rev = a*100+b*10+c*1
# print(rev)


#123456
# num = 123456

# a = num % 10  #6
# num = num // 10 #12345

# b = num % 10 #5
# num = num // 10 #1234

# c = num % 10#4
# num = num // 10#123

# d = num % 10#3
# num = num // 10#12

# e = num % 10#2
# num = num // 10#1

# f = num % 10#0

# rev = a*100000 + b*10000 + c*1000 + d*100 + e*10 + f*1

# print(rev)




# a=10
# b=10
# print(a is b)
# print(a is not b)

#mmbership operrato
# name = "siddhi"
# print("Z"in name)
# print("Z"not in name)


#WAp accept any one no check pos,neg
# no = int(input("enterany one number :"))
# if no>0:
#     print("positive number")
# if no<0:
#     print("negative no")
# if no==0:
#     print("number is zerro")

# n1 = int(input("Enter no of n1: "))
# n2 = int(input("Enter no of n2: "))
# n3 = int(input("Enter no of n3: "))
# n4 = int(input("Enter no of n4: "))
# n5 = int(input("Enter no of n5: "))

# if n1 > n2 and n1 > n3 and n1 > n4 and n1 > n5:
#     print("n1 is greater:", n1)

# elif n2 > n1 and n2 > n3 and n2 > n4 and n2 > n5:
#     print("n2 is greater:", n2)

# elif n3 > n1 and n3 > n2 and n3 > n4 and n3 > n5:
#     print("n3 is greater:", n3)

# elif n4 > n1 and n4 > n2 and n4 > n3 and n4 > n5:
#     print("n4 is greater:", n4)

# else:
#     print("n5 is greater:", n5)



# username= input("enter username:")
# password= input("enter password:")
# if username == password:
#     print('Login successful')
# else:

#     print("Invalid credintial")

# phy=int(input("enter marks phy:"))
# che=int(input("enter marks che:"))
# math=int(input("enter marks math:"))
# gender=(input("enter gender:"))
# Total=phy+che+math
# per=(Total/300)*100
# print(per)
# if per>=60 and gender=="male":
#     print("eligibal for placement")
# else:
#     print("data entry job")

#nested if else

# A=int(input("enter A:"))
# B=int(input("enter B:"))
# C=int(input("enter C:"))
# if A>B:
#     if A>C:
#         print("maximum value of A:",A)
# else:
#     if B>C:
#         print("maximum valueof B:",B)
#     else:
#         print("maximum value of C=",C)


# day=input("enter day:")
# if day =="Saturday" or day=="sauturday" or day=="Sunday" or day=="SUNDAY":
#     print("WEAKEND")
# else:
#     print("Working day")


# ch=input("enter charcter:")


# if ch=="alphabet":
#     if ch=="upercase":
#         print("It is an uppercase alphabet.")
#     else:
#         print("It is a lowercase alphabet.")
# elif ch=="digit":
#     print("It is a digit.")
# else:
#     print("It is a special character.")


# ch=ord(input("enter any character:"))
# if ch>=65 and ch<=91:
#     print("your enterd character is upper case")
# elif ch>=97 and ch<=122:
#     print("your enterd character is lower case")
# elif ch>=48 and ch<=57:
#     print("your enterd character is digit")
# else:
#     print("your character is special symbol")


# Amount=int(input("please enter Amount for withdraw :"))
# print("100 notes= ", Amount//100)
# print("50 notes= ",(Amount//100)//50)
# print("20 notes= ",((Amount//100)/50)//20)
# print("10 notes =",(((Amount//100)//50)//20)//10)
# print("5 notes=",((((Amount//100)//50)//20)//10))
           
#sting
# name="salkarsiddhi"
#  print(name[0])
#  print(name[-1])
#  print(name[1])
#  print(name[0:5])
#  print(name[1:])
#  print(name[:5])
# print(name[:])
# print(name[1:8:2])#8-1=7
# print(name[::-1])

# s = "pyhton is in a High level programming Language"
# print(s.lower())
# print(s.upper())
# print(s.swapcase())#use for upercase convert into sammll
# print(s.title())
# print(s.capitalize())

#.format metho in that value put in {}
# print('subject marks:')
# phy=50
# che=60
# math=70
# print("physics={} chemistry={} math={}".format(phy,che,math))
# print("physics={0} chemistry={1} math={2}".format(phy,che,math))
# print("physics={x} chemistry={y} math={z}".format(x=phy,y=che,z=math))
# total=phy+che+math
# print("tatal marks",f"(total)")
# print("Roll No=","7".zfill(4))#add zerro to giving length

#looping 

# for i in range(5): #i=01234
#     print(i)  #check up to bellow 5


# for i in range(1,5): #i=01234
#     print(i)  #check up to bellow 5

# for i in range(1,11,2): #i=01234
#     print(i)  #check up to bellow 5

# #for i in range(5): #i=01234
#     print(i)  #check up to bellow 5

# for i in range(1,11):
#     print(i*2)

# for i in range(1,11):
#     print(i*2, " ",i*3," " ,i*4," " ,i*5," ", i*6," " ,i*7," " ,i*8," " ,i*9," " ,i*10)
#     print()
#     print(i*11,"",i*12,"",i*13,"",i*14,"",i*15)



# remove duplicate
# name="racear"
# newname=""#racer
# for i in name :#i=r,a,c,e
#     if i not in newname:#i=ra
#         newname += i
# print(name)
# print(newname)

#reverse 54321
# for i in range(5,0,-1):
#     print(i)
    
# for i in range(10,0,-2):#10,8,6,4,2
#     print(i)
    
#reverse string
# name = "mumbai"
# n = len(name)
# print(n)

# newname = ""

# for i in range(n-1, -1, -1):   # i = 5 to 0
#     newname = newname + name[i]

# print(newname)


#palindrome
# name="abbcbbba"
# n= len(name)
# print(n)
# newname=""
# for i in range(n-1,-1,-1):
#       newname = newname + name[i]


name="abbcbba"
print(name)
print(name[::-1])
if name==name[::-1]:
   print("its palindrome")
else:
   print("not palindrome")




    
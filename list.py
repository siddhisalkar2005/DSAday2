#herogeneous all type value
#mylist=["prashant","Ashish","komal","ankush",77,"sandip",60.52,"siddhi"]
# print(mylist)
# print(type(mylist))
# print(mylist[0])
# print(mylist[1])

# print(mylist[-1])

# print(mylist[2:5])

# print(mylist[:5])

# print(mylist[1:])
# print(mylist[1:8:2])#1,8-1=7,2
# print(mylist[:])
# print(mylist[::-1])
# mylist[2]="akshy"#change the value
# print(mylist[2])

#check present or not
# if 'ankush' in mylist:
#     print("yes present")
# else:
#     print("not present")


#append() and extend() both work like same

# mylist.append("harsh")
# mylist.append("aayush")
# print(mylist)


#insert method,remove,copy
# mylist.insert(1,"sanket")
# print(mylist)

# copy
# newlist=mylist.copy("sanket")
# print(newlist)

#nested list
# mylist=[['prashant','jha'],[85.45],[400022,"yyyy"]]
# print("example of multidimeansional list")
# print(mylist)
# #print(mylist[row][col]) itis an a matrix of 2*2
# print(mylist[0][0])#prashant
# print(mylist[0][1])#jha
# print(mylist[1][0])#85.45
# print(mylist[2][0])#400022
# print(mylist[2][1])#yyyy


# list1=['prashat','jha']
# print(list1*2)

# list2=[50,25,50]
#print(list1+list2)


#delete
#list2=[50,25,50]
# del list2
# print(list2)#to all string
#del list2[2]
#print(list2)


#clear funstion
# list2=[50,25,60,'siddhi']
# list2.clear()# not delete but outout will give you empty
# print(list2)


# name="prashant"
# print(name)
# myname=list(name)#tyoecasting
# print(myname)


#reverse
# list=[2,4,5]
# list.reverse()
# print(list)


#sorting it also be in same format 
# mylist=[44,22,66,90,8]
# mylist.sort()#reverse=true
# print(mylist)
#default sorting order are acepting




#Alising in that assign a same aadress
# mylist=[44,22,90,82]
# newlist=mylist
# print(id(mylist))
# print(id(newlist))
# mylist[0]='siddhi'
# print(mylist)
# print(newlist)


#always pop from last of the element start index from i=0
# arr=[[1,2,3,4],
#     [5,4,6,7],
#     [8,9,10,11],
#     [12,13,14,15]]
# for i in range(0,4):
#     print(arr[i].pop())
# arr=[1,2,3,4,5,6]
# for i in range(1,6):
#     arr[i-1]=arr[i]
# for i in range(0,6):
#     print(arr[i],end = " ")


# a=[1,2,3,4,5,6,7,8,9]
# a[::2]=[10,20,30,40,50,60]
# print(a)


# a=[1,2,3,4,5]
# print(a[3:0:-1])







#Tuple  ======immutable

# mytuple=("prashant","akshy","aakash",'arnav',"siddhi",23,15,77,"sandip")
# print(mytuple)
# print(type(mytuple))

# mytuple[2]='sunil'
# print(mytuple) does not change bec immmutable

# init_tuple = ()#0 
# print(init_tuple.__len__())


# init_tuple_a= 'a','b'
# init_tuple_b= 'a','b'
# print(init_tuple_a==init_tuple_b)

# init_tuple_a='1','2'
# init_tuple_b='3','4'
# print(init_tuple_a+init_tuple_b)

# init_tuple=('python',)*3
# print(type(init_tuple))

# init_tuple=(1)*3 #in that does not change the value
# init_tuple[0]=2
# print(init_tuple)



#Q-10
# init_tuple=((1,2),)*7
# print(len(init_tuple[3:8]))


# names=[4,2,5,6,8,2]
# for i in names:
#     print(i)

# A=[4,0,2,5,0,1] #[4,2,5,1,0,0]
# for i in A:
#     if i==0:
#         A.remove(i)
#         A.append(i)
# print(A)

# A=[1,2,2,3,4,4,5]#####remove duplicate
# B=[ ]
# for i in A:
#     if i not in B:
#         B.append(i)
# print(B)


# list1=[1,2,3]
# list2=[2,3,4]
# list3=[3,4,5]
# for i in list1:#1
#     if i in list2 and i in list3:
#         print(i)

#wap

# n=int(input("enter your size:"))
# arr=[]
# for i in range(n):
#     val=int(input("enter value of arry: "))
#     arr.append(val)
# sum=0
# print(arr)
# for i in range(n):
#     if i+1 in range(n):
#         value=abs(arr[i]-arr[i+1])
#     sum +=value
# print(sum)


# n = int(input("Enter size: "))
# arr = []

# for i in range(n):
#     val = int(input("Enter value: "))
#     arr.append(val)

# total = 0

# print("Array:", arr)

# for i in range(n - 1):   # stop at second last index
#     value = abs(arr[i] - arr[i + 1])
#     total += value

# print("Sum:", total)



#
# for i in range(1,5):
#     if i ==3:
#         break
#     print(i)


# for i in range(1,5):
#     if i ==3:
#         continue
#     print(i)


# for i in range((1,6),"",(5,0,-1)):
#      print(i)
# for i in range(5, 0, -1):
#     print(i)



#use zip() function inside we can take multiple range function
# for i,j in zip(range(1,6),range(5,0,-1)):
#     print(i,"",j)


#WAp to move
#input=prashat*is *a*good*progrramer
#output+prasahtisagoodprogrammer

# str1=input("enter your string")
# n=len(str1)
# str2=" "
# for i in str1(*):
#     remove.str1(i)
     

# name='prashant*is *good*coder'
# newname=''
# val=''
# for i in name:
#      if i!='*':
#          newname+=i
#      else:
#         val+=i
# print(newname)
# print(str(val+newname))



# a = "prashant*is*a*good*programmer"
# b = ""
# c = ""
# for i in a:
#     if i == "*":
#         b += i
#     else:
#         c += i   
# print(b+c)



#Bodmass Rule
# a=50
# b=30
# c=20
# d=10
# print((a+b)*c/d)
# print((a-b)*c/d)
# print(a+(b*c)/d)


# x=['A','B','C']
# y=['A','B','C']
# z=[1,2,3,4]
# print(x==y)
# print(x==z)
# print(x !=z)
# print(id(x))
# print(id(y))
# print(id(z))


#anagram

# A="listen"
# B="slient"
# a=len(A)
# b=len(B)
# if counter(A)==counter(B):
#     print(" anagram")
# else:

#     print("not anagram")

# A = "listen"
# B = "slient"   
# if sorted(A) == sorted(B):
#     print("Anagram")
# else:
#     print("Not an anagram")



#wap count no in words in string

# str1="This is a my sentences"
# count =1
# for i in str1:
#     if i == ' ':
#         count+=1
# print(count)



arr = [1, 2, 3, 4]

n = len(arr)
result = [1] * n

left = 1
for i in range(n):
    result[i] = left
    left = left * arr[i]


right = 1
for i in range(n-1, -1, -1):
    result[i] = result[i] * right
    right = right * arr[i]

print(result)


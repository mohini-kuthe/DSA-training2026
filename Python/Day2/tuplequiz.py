# init_tuple=()
# print(init_tuple.__len__())
#A.None
#B.1
#C.0
#D.Exception

#Ans:0

#-------------------------------------------

# init_tuple_a='a','b'
# init_tuple_b=('a','b')
# print(init_tuple_a==init_tuple_b)

#Ans:True

#--------------------------------------------

# init_tuple_a='1','2'
# init_tuple_b=('3','4')
# print(init_tuple_a+init_tuple_b)

#Ans:('1', '2', '3', '4')

#------------------------------------------

# l=[1,2,3]
# init_tuple=('python',)*(l.__len__()-l[::-1][0])
# print(init_tuple)

#Ans:()

#------------------------------------------------

# init_tuple=('Python')
# print(type(init_tuple))

#Ans:<class 'str'>

#-------------------------------------------------

# init_tuple=(1,)*3
# init_tuple[0]=2
# print(init_tuple)

#Ans:ERROR

#--------------------------------------------------

# init_tuple=((1,2),)*7
# print(init_tuple)
# print(len(init_tuple[3:8]))

#Ans:4

#-----------------------------------------------------
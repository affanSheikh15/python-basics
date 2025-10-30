
# student = ["Affan", 22,"Male","Python"]
# print(student[3])

# slicing ka topic bhi

# student = ["Affan", 22,"Male","Python"]
# print(student[1:3:2])


# slicing range ke saath

# student = list(range(15,24,1))
# print(student)


# append method joke list me values add ke liye hota hai

# listt = [1,2,3,4,5]
# print(listt)

# listt.append(6)
# print(listt)

#ab update method joke elements ko change ya update krta hai

# listt = [1,2,"Affan","Python","Inshallah Data Scientist"]
# print(listt)

# listt[3] = "zzzz"
# print(listt)

#delete method ka 

# listt = [1,2,"Affan","Python","Inshallah Data Scientist"]
# print(listt)

# del listt[1]
# print(listt)

# reverse waala xdd

# listt = [1,2,"Affan","Python","Inshallah Data Scientist"]
# print(listt)

# listt.reverse()
# print(listt)


# PROBLEM DEF FUNCTION KRNA PHIR USER SE INPUT LENA THEN UN VALUES KA SUM KRWANA

# def sum():
#     listt=[]
#     user = int(input("Enter an value you want = "))
#     for i in range(user):
#         choice = int(input(f"Enter an number you want to add {i} = "))
#         listt.append(choice)
    
#     total = 0
#     for i in range (len(listt)):
#         total = total + listt[i]
#     return f"The sum of values is = {total} "
        
    
    
# s=sum()
# print(s)
    
# PROBLEM 2 LIST INPUT KARAO MAX OR MIN VALUE BATAO USING MIN FUNCTION
        
# def value():
#     listt=[]
#     user = int(input("Enter an value you want = "))
#     for i in range(user):
#         choice = int(input(f"Enter an number you want to add {i} = "))
#         listt.append(choice)
#     print(listt)
    
#     maximum = max(listt)
#     print(f"the maximum value of list is {maximum}")
    
#     minimum = min(listt)
#     print(f"the minimum value of list is {minimum}")
   
                  
# value()

 # PROBLEM 3 COMMON ELEMENTS BATAO 2 OR MORE LIST ME SE
                        
def common():
    s1 = [1,2,3,4,5,6]
    s2 = [1,2,7,8,9]
    s3 = [1,2,7,4,5]
   
    
    lsst_1= set(s1)
    lsst_2= set(s2)
    lsst_3= set(s3)
    
    diff_elements = lsst_1.intersection(lsst_2,lsst_3)
    print(diff_elements)
    
common()
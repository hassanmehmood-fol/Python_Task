print("hello")
  # datatype variables in python is immutable
  
x="Hassan"
x="Fatima"
print(x)

# name = "Hassan"
# name[0]="F"
# name = "Mehmood"  
# print(name[0])

#list
list=[1,2,3,4,"Hassan"]
#here you see list is mutable
list[0]=10

for i in list:
    print(i)
    
#set 
my={1,2,3,4,5,5,6}
print(my)
print(type(my))

#set
my_set=[1,2,3,4,5,3,2]
print(type(set(my_set)))
# it prints the simple list that is given above 
print(my_set)

# now it will print the unique values only, because it is converted to set
print(set(my_set))

# tuple is immutable and ordered data type
my_tuple=(1,2,3,4,5,5,6 ,2,67,8,9,10)
print(type(my_tuple))
print(my_tuple)     

#dictionary
#dictionary bydefault iteration is on keys
my_dict={
    "name":"Hassan",
    "age":22,
    "city":"Karachi"
}
for value in my_dict:
    print(value)
    
#for iterating through values we need to use .values() method
for value in my_dict.values():
    print(value)
    
#for both keys and values we use .items() method
for key,value in my_dict.items():
    print(f"Key is {key} and value is {value}")    
    
    
#Memory Management in Python
a=10
b="Hassan"
 #when we assign any value to a variable in python it creates an object in memory and a reference to that object is assigned to the variable. Means variable donot store the direct value rather it store the reference of that value.
 
 
#id() function returns the memory address of the object , so you see b=a then both will have same memory address 
print(id(a))
b=a
print(id(b))


#if we do with mutable data types the variable reference will remain same but the object value will change

#and secondly if we do with immutable data types then the variable reference will change as well as the object value will change

#Memory Allocation in Python

a=100
print(a)
print(id(a))
a=300
print(a)
print(id(a))

#there are two main areas of memory allocation in python
#1. Stack Memory  
#2. Heap Memory

#in stack memory the variable reference is stored 
#in heap memory the object value is stored






 
 




    
    
    
    
    
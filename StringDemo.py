str = "AnilPoojaKadyan@Gurh"
str1 = "Love"
str3="AnilPooja"
print(str[1])
print(str[0:4]) #if you want substring in Python
print(str+str1) #concatinate two string

print(str3 in str) #substring check

var = str.split("@")
print(var)
print(var[0])

str4 = " great "
print(str4.strip()) #remove white space in string
print(str4.lstrip())  #remove white space from left
print(str4.rstrip())  #remove white space from right

file = open('test.txt')
#print(file.read()) #read all the content from the file
#print(file.read(5)) #only 5 characters will read
#readLine() - read one single line at a time
#print(file.readline()) #first line will be read
#print(file.readline()) #second line will be read
#file.close()

#Print line by line using readLine method
#line = file.readline()
#while line!="":
#    print(line)
#    line = file.readline()

for line in file.readlines():
    print(line)

file.close()
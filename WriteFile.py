#read the file and store all the lines in list
#reverse the list
#write the list back to the file

with open('filew.txt', 'r') as readfile:
    content = readfile.readlines() #[dog,cat,bird,elephant,cow,wood]
    reversed(content) #[wood,cow,elephant,bird,cat,dog]
    with open('filew.txt', 'w') as writefile:
        for line in reversed(content):
            writefile.write(line)
            print(line)


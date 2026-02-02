

#ItemsInCart = 0
#2 items will be added to cart

#if ItemsInCart !=2: #raise Exception("Products Cart count not matching")
 #   pass

#assert(ItemsInCart == 2)# if this is false then error throw


#try, catch

try:
    with open('filewnot.txt', 'r') as readfile:
        readfile.read()

except:
    print('File not found') #File not found

try:
    with open('filewnot.txt', 'r') as readfile:
        readfile.read()

except Exception as e:
    print(e) #[Errno 2] No such file or directory: 'filewnot.txt'

finally:
    print('Always execute') #Always execute


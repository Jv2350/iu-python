# hey hii what is you name?
# my name is jayesh!!

# what yours?

# write a py script to accept a filename from user and copy the  
# 1. replace multiple spaces with single spaces1
# 2. remove all special symbols 
# 3. 


import string

fname1 = input("Enter source file name: ")
fname2 = input("Enter destination file name: ")

try: 
    with open(fname1, 'r') as f1:
        f2 = open(fname2,'w')
        flag = False

        while True:
            ch = f1.read(1)
            if ch in (' ','\t'):
                if not flag:
                    if ch == '\t':
                        ch = ' '
                    f2.write(ch)
                    flag=True
            elif (ch not in string.punctuation):
                f2.write(ch)
                flag= False
            if not ch:
                break
        f2.close()

except FileNotFoundError:
    print("Sourfile does not exists ... ")
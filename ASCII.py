#ASCII
#chr

'''print(chr(8))
print(chr(9))
print(chr(25))
print(chr(65))
print(chr(90))
print(chr(91))


#ord
print(ord("a"))
print(ord("q"))
print(ord("z"))'''

#task A-Z in single line

'''for i in range(65,91):
    print(chr(i),end=" ")'''

#a-z
'''for i in range(97,123):
    print(chr(i),end=" ")'''

#how to find name into ascii
name=input("enter name")
for i in name:
    print(i,"-",ord(i))

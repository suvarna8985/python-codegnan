#file handling
#write()
'''a=open("suvarna.txt","w")
a.write("codegnan it solutions")
a.close()'''
#update the value means we can append values
'''a=open("suvarna.txt","w")
a.write("python")
a.close()'''

#append():means add to before files
'''a=open("suvarna.txt","a")
a.write("pooja")
a.close()'''

#runtime
#1 method
'''a=open("suvarna.txt","w")
b=input("enter the data")
a.write(b)
a.close()'''
#2 method
'''a=open("suvarna.txt","w")
a.write(input())
a.close()'''

'''a=open("suvarna.txt","w")
a.write(input())
a.close()'''#in this i saved some data in suvarna.txt file after i want to read again so we have to use readlines.

#readlines()
a=open("suvarna.txt")
#print(a.read())#it will display entire content what i saved before program.
#print(a.readline())  #it will display first line.
#print(a.read(10))  #it will display 10 no.of letters.
#print(a.readlines())#it will display with \n and store in list

#the above code run one by one don't run all codes at a time.

#writelines()->it makes every object side by side
a=["suvarna","Ramana","Bhargav","sai","Rupa","teja"]
b=open("suvarna1.txt","w")
b.writelines(a)
b.close()

#i want names one after one then use join and \n.

'''a=["suvarna","Ramana","Bhargav","sai","Rupa","teja"]
b=open("suvarna1.txt","w")
b.writelines("\n".join(a))
b.close()'''

# if u want open any file in local disk
'''a=open("math.py")
print(a.read())'''#opend math.file after run

'''a=open("C:\\Users\\india\\Desktop\\python\\modules\\regex.py")  # path
print(a.read())'''








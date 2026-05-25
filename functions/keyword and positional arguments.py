#keyword and positional arguments
#there are 5 types
#1
'''def Details(id,name,mailid):
    id=10
    name="suvarna"
    mailid="suvarnachepuri123@gmail.com"
    print(id,name,mailid)
Details(id="id",name="name",mailid="suvarnachepuri123@gmail.com")'''
#2
'''def Details(id ,name,mailid):
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")
Details(id=20,name="suvarna",mailid="suvarnachepuri123@gmail.com")
#3
Details(30,"Ramana","Ramana@gmail.com")
#4
Details("Ramana",40,"suvarnachepuri123@gmail.com")
#5
Details(mailid="suvarnachepuri123@gmail.com",name="suvarna",id=20)'''

#task2
def Details(id,name,salary,designation):
    id=10
    name="suvarna"
    salary=100000
    designation="full stack developer"
    print(id,name,salary,designation)
Details(id="id",name="name",salary="salary",designation="designation")
#2
def Details(id,name,salary,designation):
    print(id,name,salary,designation)
Details(id=10,name="suvarna",salary=100000,designation="full stack developer")
#3
Details(10,"suvarna",10000,"full stack developer")
#4
Details("full stack developer",10,"suvarna",100000)
#5
Details(salary=100000,name="suvarna",id=10,designation="full stack developer")




#suma on map,eval
#1 Take 3 numbers in one line and print their sum using map().
'''a,b,c=map(int,input("enter numbers").split(" "))
print(a+b+c)'''

#2 Take a list of numbers and print only even numbers.
'''a=[10,20,4,5,6,9,10]
for i in a:
    if i%2==0:
        print(i)'''
#i want in run time
'''nums=list(map(int,input("enter numbers").split(" ")))
for i in nums:
          if i%2==0:
              print(i)'''
          
#4 Take 4 numbers using eval() and print their product.
'''a,b,c,d=eval(input("enter numbers"))
print(a*b*c*d)'''

#or map
'''a,b,c,d=map(int,input("enter numbers").split(","))
print(a*b*c*d)'''
# 5Take space-separated numbers and find maximum value.
nums=list(map(int,input("enter numbers").split(" ")))
print("the max value is",max(nums))

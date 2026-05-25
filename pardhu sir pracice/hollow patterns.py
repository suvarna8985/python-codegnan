#hollow patterns
'''  *  
 * * 
*   *
 * * 
  * '''
'''n=3
for i in range(3):
    for j in range(5):
        if(i+j==2)or(j-i==2):
            print("*",end="")
        else:
            print(" ",end="")
    print()
n=2
for i in range(2):
    for j in range(5):
        if(j-i==1)or(i+j==3):
            print("*",end="")
        else:
            print(" ",end="")
    print()'''
#2
'''
*   
**  
* * 
*  *
* * 
**  
*   

n=7
for i in range(n):
    for j in range(4):
        if(j==0)or(i==j)or(i+j==6):
            print("*",end="")
        else:
            print(" ",end="")
    print()'''


#3
'''
   *
  **
 * *
*  *
 * *
  **
   *
n=7
for i in range(n):
    for j in range(4):
        if(j==3)or(i+j==3)or(i-j==3):
            print("*",end="")
        else:
            print(" ",end="")
    print()'''
'''
*
**
* *
*  *
*****
n=5
for i in range(n):
    for j in range(i+1):
        if(j==0)or(i==n-1)or(i==j):
            print("*",end="")
        else:
            print(" ",end="")
    print()'''
'''
 *    
   * *   
  *   *  
 *     * 
*********
n=5
for i in range(n):
    for j in range(9):
        if(i==n-1)or(i+j==4)or(j-i==4):
            print("*",end="")
        else:
            print(" ",end="")
    print()'''

'''

 
    * 
   * * 
  *   * 
 *     * 
* * * * * 


n = 5

for i in range(n):
    for space in range(n-i-1):
        print(" ", end="")

    for j in range(i+1):
        if i == 0 or i == n-1 or j == 0 or j == i:
            print("* ", end="")
        else:
            print("  ", end="")
    print()'''




            





            






                  

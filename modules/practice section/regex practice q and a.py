#regex practice questions and answers
#1 Question: Check if a string contains the word "hello" (case sensitive).
'''Example:
•	"hello world" → Match
•	"Hello world" → No match'''

'''import re
while True:
    test=input("enter a string")
    pattern=r"hello"
    if re.search(pattern,test):
        print("match")
    else:
        print("no match")'''
#Question: Check if a string contains exactly 3 digits in a row.
'''Example:
•	"My code is 123" → Match
•	"My code is 12" → No match'''
#ans
'''import re
while True:
    test=input("enter a string")
    pattern=r"\d{3}"
    if re.search(pattern,test):
        print("Match")
    else:
        print("No Match")'''

#3️⃣ Match email
'''Question: Validate if a string is a valid email address.
•	Simple rule: username@domain.extension
•	Username can have letters, numbers, _
•	Domain can have letters only
•	Extension is 2-4 letters
Example:
•	"abc_123@gmail.com" → Valid
•	"abc!123@gmail.com" → Invalid'''

#ans
#^[a-zA-Z0-9_]+@[a-zA-Z]+\.[a-zA-Z]{2,4}$  ^-start,$-ending we use
'''import re
while True:
    test=input('enter u r mail')
    pattern=r"^[a-zA-Z0-9_]+@[a-zA-Z]+\.[a-zA-Z]{2,4}$"
    if re.search(pattern,test):
        print("match")
    else:
        print("no match")'''

#Question: Check if a string is a valid 10-digit Indian phone number (only digits).
'''Example:
•	"9876543210" → Valid
•	"0987654321" → Valid
•	"98765-43210" → Invalid'''
#ans
'''import re
while True:
    test=input("enter u r phone no")
    pattern=r"^\d{10}$"
    if re.search(pattern,test):
        print("valid")
    else:
        print("In valid")'''

#Question: Validate date in format DD-MM-YYYY.
'''•	Day: 01–31
•	Month: 01–12
•	Year: 1900–2099
Example:
•	"15-02-2026" → Valid
•	"31-13-2026" → Invalid'''

#ans

import re
'''while True:
    test=input("enter date")
    pattern=r"^(0[1-9]|[12][0-9]|3[01])-(0[1-9]|1[0-2])-(19\d{2}|20\d{2})"
    if re.search(pattern,test):
        print("valid")
    else:
        print("In valid")'''
#Question: From a sentence, extract all words that start with an uppercase letter.
'''Example:
•	"My Name is Suvarna" → ["My", "Name", "Suvarna"]'''
#ans
'''import re
sentence="My Name is Suvarna"
pattern=r"\b[A-Z][a-zA-Z]*\b"  #\b means word boundary
result=re.findall(pattern,sentence)
print(result)'''

#in interview point

'''We use re.findall() to extract all words that start with a capital letter.
The pattern \b[A-Z][a-zA-Z]*\b matches words where:

The first letter is uppercase

Followed by letters

And ensures complete word matching'''

#








"----------------------------------------"
"f string"
"--------------------------------------"

name = "Haresh"
age = 30

string = f"My name is {name}"
print(f"my name is {name}, age is {age}")

test_case_id = 101
status = "PASS"
print(f"TestCase {test_case_id:03} executed successfully → {status}")

# we can evaluate expression using f string
english = 70
maths=50
marathi = 92

total_marks = f"I got total marks {english+maths+marathi}"


#printing dictionary key-value
Geek = {'Id':1, 'Name':'Haresh'}
print(f"Id of {Geek['Name']} is {Geek['Id']}")


#float number formattting
pi = 3.14159265
print(f"{pi:.2f}")     # .2f means 2 decimal places



#Debugging
myname = "harrya"
#right align
print(f"{myname=}")



"--------------------------------------------------------------------------"
"                   String Methods                          "
"-------------------------------------------------------------------------"

#string slicing
name = "haresh shweta"
name[0:3]   #Har
name[2]     #r
name[3:9]   #esh sh
name[-4:-1]  #wet
name[3:]    #esh shweta

name[1:9:2]  #aehs   jumping 2 characters


name.upper()    #all letters to uppercase
name.lower()    #all letters to lowercase
name.capitalize()   #first letter capitalize


#Check if letter is present in word
print("a" in name)    #True
print("at" not in name)   #True

#----------------------------------------------------------------

"   join() "

lst=['My','name','is','Haresh']
join_lst = " ".join(lst)

# " " means space is used in between words to join
# we can specify anything to join
"-".join(lst)        #'My-name-is-Haresh'


#convert list of numbers into integer
str_int_lst = ['1','2','3','4']
int_join = int("".join(str_int_lst))

#Convert list of numbers into string of joined number
int_lst = [1,2,3,4]
num = "".join(map(str,int_lst))


#--------------------------------------------------------

"    Split()   "
#used to divide string by specific charater

str = "My name is Haresh"
str.split()    # ['My', 'name', 'is', 'Haresh']      Default limiter is space
str.split('a')    #['My n', 'me is H', 'resh']

dic = "ABC:123,XYZ:456"
word = dic.split(',')   #['ABC:123', 'XYZ:456']


#-------------------------------------------------

name.count('a')             #returns count of occurances of a letter

name.replace('a','A')       #'hAresh shwetA'

name.find('a')              #returns first index of character
                            #if element not find then returns -1

name.startswith("a")    #False
name.endswith("a")      #True

name.strip()     # remove spaces both sides
name.lstrip()    # remove left spaces
name.rstrip()    # remove right spaces
name.strip("h")  # remove specific character. all occurrences of the given character from the beginning and end only

text = "###hello###"
text.strip("#")

"Haresh".isalpha()     # True
"1234".isdigit()       # True
"abc123".isalnum()     # True




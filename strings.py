str1="hai i am suppi,i am a python developer"
print(str1)

str1="hai i am suppi\ni am a python developer"  #nxt line
print(str1)

str1="hai i am suppi\ti am a python developer" #tab space
print(str1)
  
  
  
  
# String concatenation examples
first_name = "Suprith"
print(len(first_name))
last_name = "Telagadi"
print(len(last_name))
full_name = first_name + " " + last_name
print("Full name:", full_name)

# Concatenating with other strings
greeting = "Hello, " + full_name + "!"
print(greeting)

# Concatenating using += operator
message = "Welcome "
message += full_name
print(message)
len1=len(full_name)     #it include void spaces also 
print("Length of full name:", len1)
#in length calculation it includes spaces ,spl charectors like $@ also

#indexing
str1= "apna"
str2="college"
str3= str1+" "+str2
print(str3)
print(str3[0])

print(str3[4])
print(str3[5])

#str3[4] = 'C' 
# This will raise an error because strings are immutable in Python
#we cant modify /manuplate the strings in python.......

#slicing
str5="raja ram"

print(len(str5))  # Output: 8
print(str5[0:4])  # Output: raja
print(str5[5:])   # Output: ram
 
#str[starting_index:ending_index] ending_index is not included but starting_index is included

print(str5[1:3])   # Output: aj
print(str5[5:7])   # Output: ra
print(str5[6:8])    # Output: am

print(str5[5:8])  # Output: ram

print(str5[5:len(str5)]) # Output: ram

print(str5[0:8:2])  #output :rj a
#string[start:stop:step].






wow ="apna college"
print(len(wow))  # Output: 12
print(wow[:4])# [0:4]
print(wow[5:])   # [5:12]


#negative indexing


#str[starting_index:ending_index]
xxx="apple"
print(xxx)
print(xxx[-1])  # Output: e
print(xxx[-2])  # Output: l
print(xxx[-3:-1])  # Output: pl    #starting from -3 to -1 (not including -1)
print(xxx[-5:-1])  # Output: appl  #start index included but end index not included


#slicing with negative indexing
print(xxx[-5:])  # Output: apple  #from -5 to end
print(xxx[-5:-2])  # Output: app  #from -5 to -2 (not including -2)
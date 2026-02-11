# String Functions Examples
sample = "  Hello, Python World!  "

# Convert to uppercase
print(sample.upper())  # '  HELLO, PYTHON WORLD!  '
print(sample.isupper())  # False ; checks if all characters are uppercase


# Convert to lowercase
print(sample.lower())  # '  hello, python world!  '
print(sample.islower())  # False ; checks if all characters are lowercase

# Remove leading/trailing whitespace
print(sample.strip())  # 'Hello, Python World!'

# Replace substring
print(sample.replace("Python", "Java"))  # '  Hello, Java World!  '



# Find substring
print(sample.find("Python"))  # 9 (index where 'Python' starts)
#returns first index of the first occurence




# Count occurrences
print(sample.count("o"))  # 3 ;count the occurrences of substring in a string
#count the number of times 'o' appears in the string`




# Split string into list

print(sample.split(","))  # ['  Hello', ' Python World!  ']
print(sample.split())  # ['Hello,', 'Python', 'World!'] ;splits by whitespace by default
print(sample.split("o"))  # ['  Hell', ', Pyth', 'n W', 'rld!  ']




# Check if string starts with a substring
print(sample.startswith("  He"))  # True

# Check if string ends with a substring
print(sample.endswith("!  "))  # True

# Join list of strings
words = ["Python", "is", "fun"]
print(" ".join(words))  # 'Python is fun'

print("@".join(words))  # 'Python@is@fun'








str ="i am coder"
str.endswith("er")  # True returns true if the string ends with  substring "er"
print(str.endswith("er"))  # True
print(str.endswith("e"))  # False


str.startswith("i")  # True returns true if the string starts with substring "i"
print(str.startswith("i"))  # True
print(str.startswith("am"))  # False




str.capitalize()  # capitalizes the first character of the string
print(str.capitalize())  # 'I am coder'



www = "i am python developer"
print(www.capitalize())  # 'I am python developer'
print(www) # 'i am python developer' ; original string remains unchanged


xxx = "i am python developer"
xxx= xxx.capitalize()
print(xxx)  # 'I am python developer' ; now the original string is changed


print(xxx.replace('o','a'))


zzz= "i am from studying python from apna college"
print(zzz.find('from'))  # 5 ; returns the index of the first occurrence of 'from'
print(zzz.find('from', 6))  # 26 ; starts searching from index 6
print(zzz.find('q'))   # -1 ; returns -1 if substring is not found


print(zzz.count('from'))  # 2 ; counts the number of occurrences of 'from'
print(zzz.count('from', 0, 20))  # 1 ; counts occurrences of 'from' in the first 20 characters

print(zzz.count("o"))  # 4 ; counts the number of occurrences of 'o' in the string
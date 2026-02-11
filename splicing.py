
str5="raja ram"

print(str5[0:8:2])  #output :rj a

#string[start:stop:step].


# The line print(str5[0:8:2]) uses Python string slicing with a step value.

# Here's what it means:


# str5 is "raja ram"
# The slice [0:8:2] means:
# Start at index 0 (the first character)
# Go up to, but not including, index 8 (the end of the string)
# Take every 2nd character (step of 2)
# So, it picks characters at positions 0, 2, 4, 6:

# str5[0] = 'r'
# str5[2] = 'j'
# str5[4] = ' '
# str5[6] = 'a'
# The output will be:rj a


print(str5[0:8:3])


#The line print(str5[0:8:3]) uses string slicing with a step of 3.
# Given:
# str5 = "raja ram"
# The slice [0:8:3] means:
# Start at index 0
# Go up to, but not including, index 8
# Take every 3rd character
# So, it picks characters at positions:

# 0: 'r'
# 3: 'a'
# 6: 'a'
# The output will be:'raa'
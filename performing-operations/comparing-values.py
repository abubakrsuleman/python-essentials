nil = 0 
num = 0
max = 1
upper_case = 'A'
lower_case = 'a'

#one equals(=) means assign, two equals(==) means equal to, useful to compare if two values are the same, returning True if equal/same or False if NOT equal/same.
#nil==num either returns True or False boolean values, it returns True as nil(0) is same value as num(0).
print('Equality :\t',nil,'==',num,nil==num)
print('Equality :\t',upper_case,'==',lower_case,upper_case==lower_case) # Should return False.
# The reason Python displays this result at all is because it represents characters using Unicode.
# 'A' is represented by the Unicode value 65,
# whilst 'a' is represented by the Unicode value 97.
# ord() is a built-in Python function that returns the Unicode code point (integer value) of a single character.
print(upper_case,'in Unicode: ',ord(upper_case))
print(lower_case,'in Unicode: ',ord(lower_case))

print('Less Than with Unicode Characters/Python Strings :\t',upper_case,'<',lower_case,upper_case<lower_case) # Should return True.
print('Greater Than with Unicode Characters/Python Strings :\t',upper_case,'>',lower_case,upper_case>lower_case) # Should return False.

# With greater than (>) or less than (<) operands:
# 'A' < 'a' is True because 65 < 97.
# 'A' > 'a' is False because 65 > 97 is False.

#Showcasing Inequality/Not Equal to in Python between two values. != is used to represent not equal to whilst == is used to represent equals to.
#In Python, False is equivalent to 0, and True is equivalent to 1 when comparing numeric values. bool(0) returns False, bool(1) returns True.
print('Inequality :\t', nil, '!=',max, nil != max) 

#Greater and Lesser Than with numbers
print('Greater :\t', nil,'>', max, nil > max) # returns False as 0 is NOT greater than 1.
print('Lesser :\t', nil,'<', max, nil < max) # returns True as 0 is lesser than 1.

#Greater Than Or Equal To & Lesser Than Or Equal To
print('More or Equal To :\t', nil, '>=', num, nil >= num) # returns True as 0 is equal to 0.
print('Less or Equal To :\t', max, '<=', num, max <= num) # returns False as 1 is NOT lesser than 0 and 1 is also NOT equal to 0.
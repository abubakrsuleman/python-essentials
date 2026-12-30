# Casting/Converting Data Types.
a = input('Enter a number: ')
b = input('Now Enter another number: ')
total_sum = a + b 
# If not converted to integers or floats, Python will join the strings together.
# So instead of 60 + 40 displaying 100, it will display 6040.
# We can find out the data type of a variable using the built-in function type().
# Since we have not explicitly stated that the inputs must be integers or floats,
# they will be stored as strings by default.
print('\nResult & Data Type of Total Sum:',total_sum, type(total_sum))

# Casting it to be integer so 60 + 40 returns 100 NOT 6040.
total_sum = int(a) + int(b)
print('\nResult & Data Type of Total Sum:',total_sum, type(total_sum))
#Casting it to be integer so 60 + 40 returns 100.0 NOT 100.
float_total_sum = float(total_sum) # or total_sum = float(a) + float(b) .
print('\nResult & Data Type of Total Sum:',float_total_sum, type(float_total_sum))

# Converting the integer value of the variable total_sum into its corresponding Unicode character.
# The total sum of 100 represents the unicode character: d .
total_sum_to_unicode_character = chr(int(total_sum))
print('\nResult & Data Type of Total Sum:',total_sum_to_unicode_character, type(total_sum_to_unicode_character))

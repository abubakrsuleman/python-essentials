# End of Line Error: EOL while scanning string literal
#This error occurs when a string is missing its closing quotation mark, causing Python to reach the end of the line before the text is properly closed.
#Uncomment line 4 to see the error.
#print('Python Essentials) 

repo_name = 'Python Essentials'

#Incorrect/Misspelled variable name. NameError: name 'rep_nam' is not defined
# correct solution is either to replace the print line with print(repo_name) or change repo_name = 'Python Essentials' to rep_nam = 'Python Essentials' 
# depending on where you messed up. I put the wrong name in the print function so i will change it to print(repo_name)
#Uncomment line 12 to see the error.
#print(rep_nam)

#Consquences of initalising number variables but not clearly setting the order in which operations should be performed.
num = 3
print("Wrong Output")
print(num * 8 + 4) 
# The expected result should be 36 however it has displayed 28 as it has done 3 * 8 = 24 then added 4 afterwards instead of timing 3 with 8+4 which would be 3 * 12 = 36
# This is fixed with the correct parentheses to ensure that it displays the correct output
print("Correct Output")
print(num * (8+4))

#Quick tip to display text and integer values on one line via data casting by using the in-built class str() to convert the integer value to a string to display on the same line.
print("Correct Output:",str(num * (8+4)))
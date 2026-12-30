#initalising list with three elements
quarter = ['January','February','March']

# to access each item it would be 
#             item 0     item 1    item 2
# quarter = ['January','February','March']
# NOT
#             item 1     item 2    item 3
# quarter = ['January','February','March']
# as list count from 0 not 1 so a list of three items would be 0 to 2 inclusive NOT 1 to 3 inclusive.
#Example below of me using each item in the list separately.
print('First Month :', quarter[0]) # first item is [0] NOT [1]
print('Second Month :', quarter[1]) # second item is [1] NOT [2]
print('Third Month :', quarter[2]) # third item is [2] not [3]
# as it counts from 0 to 2 inclusive(including 0) NOT 1 to 3 inclusive.

#creating a multi-dimensional list consisting of two elements instead of a simple one element list.
coords = [ [1, 2, 3], [4, 5, 6] ]
#statements that display the values contained in two specific inner list elements.
print('\nTop Left 0,0:', coords[0][0]) # This displays 1 as the first list (left) [0], first element [0] has the value of 1.
print('\nBottom Right 1,2:', coords[1][2]) # This displays 6 as the second list (right) [1], third element [2] has the value of 6.
# Index          Value
# coords[0][0]     1
# coords[0][1]     2
# coords[0][2]     3
# coords[1][0]     4
# coords[1][1]     5
# coords[1][2]     6

#Statement to display just one character of a string value, which i did from my simple list of months.
print('\nSecond Month First Letter: ', quarter[1][0])
# [1] which is the second item in the list named quarter with the string value: February and the first character [0] of it is F.
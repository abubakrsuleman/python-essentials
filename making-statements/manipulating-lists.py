#initalising lists
basket = ['Apple','Bun','Cola']
crate = ['Egg','Fig','Grape']

#Displaying entire contents of a list and it's length using Python's Built-In Class len().
print('Basket List:',basket)
print('Basket Total Elements:', len(basket))

#Adding/Appending items to the list basket.
basket.append('Damson')
print('Appended:', basket)

#Removing last item in list basket, using Python's Built-In Class pop().
print('Last Item Removed:',basket.pop())
print('Basket List:', basket)

#Adding statements to add all the elements of the second list crate, 
#to the first list basket and displaying all the elements/items of the first list
#followed by removing elements and displaying the first list again.


#Adding all elements from second list(crate) to the first list(basket)
basket.extend(crate)
print('Extended:',basket)
del basket[1] # deletes element/item 2 which is bun.
print('Item Removed:',basket)
del basket[1:3]
#Starts at item 2 [1], removes every item up to but not including item 4 [3], and leaves everything after that unchanged.
#so it should only remove item 2 element[1] and item 3 element[2] but leave item 4[3] and onwards alone.
# meaning it should remove Cola and Egg.
print('Slice Removed',basket)


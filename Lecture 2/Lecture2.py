#lecture2

#numbers

#int , whole number, positive, negative, WITHOUT DECIMAL, UNLIMITED LENGTH

x = 1
y = 3949494
print(x,y)
#Float, same as int but used for decimal can also be used for scientific notation
x = 1.01
y = 12E4
print(x, y)

#BITWISE
    #AND -> a & b
    #OR -> a | b    
    #XOR -> a^b
    #NOT -> ~a

#STRINGS
    # The + Operator contecates strings
greeting = 'hello'
name = 'jp'

print(greeting + name)
    # The * operator replicates strings
print(greeting*3)
    # Len() returns length of string
print(len(greeting))

#indexing Characterins in a string are indexed using zero-based indexing using square bracket notation
s = 'abcdefg'

print(s[1])

#slicing
    #Indexing as: [start_index : end_index : step] returns a slice of a string.

    #The start_index is included.!!!!!

    #The end_index is excluded.!!!!

# From position 2 to 5 (not including 5)
s = 'abcdefg'
print(s[2:5])

#LISTS
    #Lists are collections of objects, having the following properties:
        #Allow duplicate members
        #Can store multiple types
        #Can be nested
        #Ordered
        #Mutable
        #can have variable length
    #Objects are stored in the list in order, and can be modified

    #List are implemented as DYNAMIC ARRAYS

    #Define a list by writing comma seperated values in square brackets []
        #len functions returns the length of a list
    
list1 = []   # creates an empty list
list2 = [1, 2, 3, 2, 1]
list3 = [True, 3.14, 2, "one"]
list4 = [[1, 2, 3], 2, "seven"]

print('list1 length:', len(list1))
print('list2 length:', len(list2))
print('list3 length:', len(list3))
print('list4 length:', len(list4))



#TUPLES
    #   Tuples are a collection of objects, similar to lists:
        #Allow duplicate members
        #Can store multiple types
        #Can be nested
        #oredered

    #Create a tuple
    t = (1,1, 'two', 3,14)


#Dictionaries
    #Dictionaries act as efficent lookup tables of key:item pairs
        
        #ORDER
                #As of python 3.7, dictionaries are ordered
                    #In py 3.6 and earlier dictionaries are unordered
                    #No positional index
                #Operations like concenation, repitition and slicing are not available in either case
            #Accessed by keys
                #No duplicate members
                #Each KEY must be unique 
            #MUTABLE
            #Nestable
            #Dynamically size

                     

# An empty dictionary can be created using {}. Values are then
# assigned to keys using a syntax similar to lists:
    
d = {}

d['Python'] = 'Snake' # Key 'Python' has value "Snake"

d[4] = 7              # Key 4 has value 7

print(d)

# Once a dictionary has been created, values corresponding to a
# key can be accessed:

print(d['Python'])

# Define a dictionary explicitly

age = {'Amy':20, 'Ben':40, 'Chris':35}
age

# different types

age = {'Amy':20, 'Ben':40, 'Chris':35, 100:'old'}
age

# no duplicated keys

age = {'Amy':20, 'Ben':40, 'Chris':35, 'Chris':45}
age

# change the value of the specified key (mutable)

age['Amy'] += 22
# Equivalent to: age['Amy'] = age['Amy'] + 22
age

# if the key is not in the dictionary, 
# the new key:value pair will be added

age['David'] = 28
age

# The `in` operator checks whether a key is present within the dictionary

print('Amy' in age)
print('Emma' in age)

# The `del` command removes the specified key:value pair.

del age['Amy']
age



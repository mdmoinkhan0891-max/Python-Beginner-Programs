# program to check double spaces in a string
name = "moin khan is a  cse student"
print(name.find("  ")) # it will return the index of first double space
print(name.replace("  ", " ")) # it will replace double space with single space
print(name) # strings are immutable so it will not change the original string
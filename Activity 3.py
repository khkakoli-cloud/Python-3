# Take an input from user and store it in a variable
#input a word
text = str(input("Enter a string:"))
# Reverse String
#using step
revText = text[:: -1]
text = revText
print("Reverse of given string is:")
print(text)
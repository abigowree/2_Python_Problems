# 1)
sentence = "Emma-is-a-data-scientist"
science = sentence.split('-')
for i in science:
    print(i)
    
# without using inbuilt function
sentence = "Emma-is-a-data-scientist"
word = "" 
for letter in sentence:
    if letter == "-":
        print(word)  
        word = ""    
    else:
        word += letter 
print(word) 

# 2)
str = "Python"
reverse = str[::-1]
print(reverse)

# without using inbuilt function
str = "Python"
reverse = ""
for i in str:
    reverse = i + reverse
print(reverse)

# 3)
text = "Hello World"
count = 0
for char in text:
    if char.isalpha():
        if char.lower() not in "aeiou":
            count += 1
print("consonants:", count)

# 4)
str = "Python is awesome"
print(str.replace(" ", ""))

# 5)
password = input("Enter your password: ")

if len(password) >= 8 and any(char in "!@#$%^&*()_+-=[]{}|;:,.<>?" for char in password):
    print("Password is strong")
else:
    print("Password is weak")
    print("It must be at least 8 characters long and have a special character like !, @, or #.")

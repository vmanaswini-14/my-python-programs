n=input("enter file name :")
with open(n,'r') as f :
     lines = f.readlines()
new_lines = len(lines)
new_words = sum(len(line.split()) for line in lines )
new_characters = sum(len(line) for line in lines )

print(new_lines)
print(new_words)
print(new_characters)





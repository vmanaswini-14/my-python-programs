name = input( "Enter your name: ")
print(len(name))
if len(name) < 3:
    print("Name should contain atleast 3 characters")
elif len(name) > 50:
    print("Name should  not contain more than  50 characters")
else:
    print("Good name!!")
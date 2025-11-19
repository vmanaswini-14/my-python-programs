secret = 23
i=0
j=2
while i<=j:
    num = int(input("Guess number : "))
    i=i+1
    if num == secret:
        print("Correct done itt ")
        break
    else:
        print("Sorry you didnt guess it only 3 chances ")


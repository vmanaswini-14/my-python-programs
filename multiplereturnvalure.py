def calculator(numbers):
    total=sum(numbers)
    a=len(numbers)
    mean=total/a
    maximum=max(numbers)
    minimum=min(numbers)
    return total,mean,maximum,minimum


numbers=list(map(int,input("Enter numbers:").split()))
mean,maximum,minimum,total = calculator(numbers)
print(numbers)
print(mean)
print(total)
print(maximum)
print(minimum)

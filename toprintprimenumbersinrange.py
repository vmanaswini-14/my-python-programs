n = int(input('enter number n : '))
if n>1 :
    for n in range (2,n+1):
        is_prime=True
        for i in range(2,n):
            if n % i == 0:
                is_prime=False
                break
        if is_prime:
            print(n, end=" ")  # end=" " → each print is separated by a space.ss

    
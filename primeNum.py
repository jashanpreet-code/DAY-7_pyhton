ad = int(input("enter a number:"))

def is_prime(num):
    for i in range(2, num):
        if num % i == 0:
            return False
        else:
            return True

is_prime(ad)

if is_prime(ad):
        print(f"{ad} is a prime number")
else:
    print(f"{ad} is not a prime number")        
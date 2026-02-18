import math
num = 12345

def extract_diigts(num):
    count = 0
    while (num > 0):
        last_digit = num % 10
        count += 1
        num //= 10
        
    return count

def count_digits(num):
    return int(math.log(num, 10)+1)

print(extract_diigts(num))
print(count_digits(num))


num1 = 10400

def reverse_number(num):
    rev_num = 0
    while (num > 0):
        last_digit = num % 10
        rev_num = (rev_num * 10) + last_digit
        num //= 10
        
    return rev_num

print(reverse_number(num))
print(reverse_number(num1))

num2 = 1331
num3 = 7

def check_pallindrome_num(num):
    original = num
    rev_num = 0
    while (num > 0):
        last_digit = num % 10
        rev_num = (rev_num * 10) + last_digit
        num //= 10
        
    if (rev_num == original):
        return True
    return False

print(check_pallindrome_num(num1))
print(check_pallindrome_num(num2))
print(check_pallindrome_num(num3))

num4 = 371
num5 = 1634

def check_armstrong(num):
    if num == 0:
        return True
    
    digits = int(math.log(num, 10)+1)
    original = num
    new_num = 0
    while (num > 0):
        last_digit = num % 10
        cube = last_digit**digits
        new_num += cube
        num //= 10
        
    print(new_num, original)
    if (new_num == original):
        return True
    return False

print(check_armstrong(num3))
print(check_armstrong(num4))
print(check_armstrong(num5))

def all_divisors(num):
    arr = []
    root = int(math.sqrt(num))
    for i in range(1, root+1):
        if (num % i == 0):
            arr.append(i)
            if (i != num//i ):
                arr.append(num//i)
                
    return arr

print(all_divisors(36))
print(all_divisors(1024))

def check_prime(num):
    if num <= 1:
        return False
    if num == 2:
        return True
    
    root = int(math.sqrt(num))
    for i in range(2, root+1):
        if (num % i == 0):
            return False
    return True
    
print(check_prime(91))
print(check_prime(13))
print(check_prime(25))
print(check_prime(1))
print(check_prime(2))


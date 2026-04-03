def is_palindrome(n):
    # Проверяет, является ли число палиндромом.
    return str(n) == str(n)[::-1]

def is_prime(n):
    # Проверяет, является ли число простым.
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def is_even(n):
    # Проверяет, является ли число чётным.
    return n % 2 == 0

def is_valid_password(password):
    parts = password.split(':')
    if len(parts) != 3:
        return False


    a = int(parts[0])
    b = int(parts[1])
    c = int(parts[2])


    if not (is_palindrome(a) and is_prime(b) and is_even(c)):
        return False

    # Все числа должны быть натуральными (больше 0)
    if a <= 0 or b <= 0 or c <= 0:
        return False

    return True

print(is_valid_password('1221:101:22'))
print(is_valid_password('565:30:50'))
print(is_valid_password('112:7:9'))
print(is_valid_password('1221:101:22:22'))

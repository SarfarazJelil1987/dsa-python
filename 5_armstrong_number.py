def is_armstrong_number(num):

    num_digits = len(str(num))
    original_num = num
    sum = 0

    while num > 0:
        digit = num % 10
        sum = sum + (digit ** num_digits)
        num = num // 10

    return sum == original_num

print(is_armstrong_number(153))
print(is_armstrong_number(1634))
print(is_armstrong_number(1234))
def count_digits(num):

    num_digits = 0
    while num > 0:
        num_digits += 1
        num = num // 10

    print(num_digits)

count_digits(123451111)
        
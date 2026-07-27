def extract_digits(num):
    while num > 0:
        digit = num % 10
        num = num // 10
        print(digit)
    

extract_digits(12345)
def digit_root(num):
    str_num = str(num)
    sum = 0
    for digit_str in str_num:
        digit = int(digit_str)
        sum += digit
    if sum > 9: 
        return digit_root(sum)
    else:
        return sum

# 111111111111111
def calculate_area_triangle(base, height):
    area = base * height // 2
    return area



print('Exercise 1:', calculate_area_triangle(10, 5))


# 22222222222222

def simple_interest(principal,rate,time):
    interest=  (principal * rate * time) // 100
    return interest


print('Exercise 2:', simple_interest(1000, 5, 2))


# 3333333333333

def apply_discount(price,discount):
    new_price = price - (price * discount // 100 )
    return new_price


print('Exercise 3:', apply_discount(100, 25))


# 444444444444444
def convert_temperature(temperature, unit ):
    if unit == 'C':
       return (temperature * 9/5) + 32
    else: return (temperature - 32) * 5/9 


print('Exercise 4: Convert 0°C to Fahrenheit:', convert_temperature(0, 'C'))
print('Exercise 4: Convert 32°F to Celsius:', convert_temperature(32, 'F'))

# 55555555555555555555

def sum_to(n):
    sum_total = 0 
    for i in range(1, n + 1):
        sum_total += i 
    return sum_total


print('Exercise 5:', sum_to(6))


#  666666666666666666
def largest(num1, num2, num3):
    if num1 > num2 and num1 > num3:
        return num1
    elif  num2 > num1 and num2 > num3:
        return num2
    else:
        return num3


print('Exercise 6:', largest(1, 2, 3))



# 7777777777777777777
def calculate_tip(bill,tip):
    with_tip = bill * tip // 100
    return with_tip

print('Exercise 7:', calculate_tip(50, 20))

#8888888888888888888

def product(*args):
    res = 1
    for num in args:
        res *= num
    return res

print('Exercise 8:', product(2, 5, 5))


# 9999999999999999

def basic_calculator(num1, num2, operation):
    if operation == 'add':
        return num1+num2
    elif operation == 'subtract':
        return num1-num2
    elif operation == 'multiply':
        return num1*num2
    else: return num1/num2


print('Exercise 9 Result:', basic_calculator(10, 5, "subtract"))
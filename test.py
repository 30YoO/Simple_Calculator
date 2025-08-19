num1 = int(input('Enter first number - '))
num2 = int(input('Enter second number - '))
oper = input('Enter operation (+,-,*,/) - ')
if oper == '+':
    print(num1 + num2)
elif oper == '-':
    print(num1 - num2)
elif oper == '*':
    print(num1 * num2)
elif oper == '/':
    if num2 != 0:
        print(num1 / num2)
    else:
        print('We cannot divide by zero')
else:
    print('Unknown operation')












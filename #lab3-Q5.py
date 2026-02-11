#lab3-Q5
calulate_it=input('choose one Addition or Subtraction or Multiplication or Division:')
number1=int(input('enter number 1:'))
number2=int(input('enter number 2:'))
match calulate_it:
    case 'Addition':
        print('the result of Addition is:',number1+number2)
    case 'Subtraction':
        print('the result of Subtraction is:',number1-number2)
    case 'Multiplication':
        print('the result of Multiplication is:',number1*number2)
    case 'Division':
        print('the result of Division is:',number1/number2)


#lab3-Q6
score=int(input('enter the student score:'))
if score >=60:
    print('passed')
else:
    print('failed')
if score>=90:
    greed='A'
elif score>=80:
    greed='B'
elif score >=70:
    greed='C'
elif score>=60:
    greed='D'
else:
    greed='F'
match greed:
    case 'A':
     print('excellent')
    case 'B':
     print('vere good')
    case 'C':
     print('good')
    case 'D':
      print('fair')
    case 'F':
      print('try agein')

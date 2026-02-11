#lab3-Q4
colour=input('enter colour name:red,yellow,green :')
if colour =='':
    print('the input is not empty')
match colour :
    case 'red':
        print('stop')
    case 'yellow':
        print('ready')
    case 'green':
        print('go')

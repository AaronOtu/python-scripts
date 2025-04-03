



def solve(a,b):
    print(f'Current values:a => {a}, b => {b}')
    if a == 0:
     print(b)
    else:
     solve(b%a,a)
   


solve(20,50)


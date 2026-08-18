#menu calculate_v1#

def choise_add(a,b):
    return a+b
def choise_sub(a,b):
    return a-b
def choise_div(a,b):
    if a>=b:
        return(a/b)
    else:
        return(b/a)
def choise_mult(a,b):
    return a*b
while True :
    print(">Main Manu<")
    print("1->Add")
    print("2->sub")
    print("3->mult")
    print("4->div")
    print("5->exit")
    choise=int(input("Enter you choise:"))
    if choise ==5:
        print("Exit...")
        break
    elif choise>5 or choise<1:
        print("coming soon")
    else:
        a=int(input("Enter fist number:"))
        b=int(input("Enter second number:"))
        if choise == 1:
            print(choise_add(a,b))
        elif choise == 2:
            print(choise_sub(a,b))
        elif choise == 3:
            print(choise_mult(a,b))
        elif choise == 4 :
            print(choise_div(a,b))
    

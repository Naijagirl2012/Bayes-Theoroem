def find(a,b):
    if a==1:
        p_a=0.2
        if b==1:
            p_bga=0.85
        elif b==2:
            p_bga=0.15
        else:
            print("invalid choice")  
        p_a_and_b=p_a*p_bga
        print(p_bga)    
        print(p_a_and_b)  
    elif a==2:
        p_a=0.8
        if b==1:
            p_bga=0.02
        elif b==2:
            p_bga=0.98
        else:
            print("invalid choice")  
        p_a_and_b=p_a*p_bga
        print(p_bga)    
        print(p_a_and_b)      
    else:
        print("invalid choice")
a=int(input("enter your choice 1/2"))
b=int(input("enter your choice 1/2"))
print("required probability")
find(a,b)
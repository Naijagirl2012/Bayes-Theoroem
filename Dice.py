import random
dice=int(input("enter the number of sides"))
d=(1,2,3,4,5,6)
n=int(input("enter the number of times you want to roll the dice"))
result=random.choice(d)
print(result)
def change(x,y):
    ans = x - y
    return ans
ap = int(input("enter the ammount you paid: "))
bill = int(input("enter the ammount you owe: "))
print(change(ap,bill))
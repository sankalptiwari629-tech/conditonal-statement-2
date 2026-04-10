weight=int(input("enter weight= "))
unit=input("(L)bs or (K)g:")
if unit.upper() =="L":
    converted=weight*0.45
    print(f"you are {converted:.2f} kilos")
else:
    converted=weight/0.45
    print(f"you are {converted:.2f} pounds")

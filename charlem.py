name=input("enter your name: ")
if len(name)<3:
    print("name must be at least 3 characters")
    
elif len(name)>20:
    print("name must be less than 20 characters")
else:
    print("name looks good")

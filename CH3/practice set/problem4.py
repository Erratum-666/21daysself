a=input("enter a string:")

if "  " in a:
    print("Double space found")
    while "  " in a:
        a = a.replace("  ", " ")
    print("Spaces Filled")    
    print(a)
else:
    print("No double space found")


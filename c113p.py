try:
    age=int(input("enter your age:"))

    if age<18:
        raise ValueError
    else:
        print("your age is valid in our programme")
except ValueError:
    print("age is not valid")
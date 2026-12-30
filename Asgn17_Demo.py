import Asgn17_Arithmetic

def main():
    No1 = int(input("Enter First Number : "))
    No2 = int(input("Enter Second Number : "))

    Ret = Asgn17_Arithmetic.Add(No1,No2)
    print("Addition is : ",Ret)

    Ret = Asgn17_Arithmetic.Sub(No1,No2)
    print("Substraction is : ",Ret)

    Ret = Asgn17_Arithmetic.Mult(No1,No2)
    print("Multiplication is : ",Ret)

    Ret = Asgn17_Arithmetic.Div(No1,No2)
    print("Division is : ",Ret)

if __name__ == "__main__":
    main()    
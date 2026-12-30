def SumFactors(no):
    Sum = 0

    for i in range(1,no):
        if no % i == 0:
            Sum = Sum + i

    return Sum

def main():
    Value = int(input("Enter Number : "))

    Ret = SumFactors(Value)

    print("Addition of Factors is : ",Ret)

if __name__ == "__main__":
    main()            
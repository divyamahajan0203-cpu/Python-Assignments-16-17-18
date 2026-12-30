import Asgn18_MarvellousNum

def ListPrime(Data):

    Sum = 0

    for i in Data:
        Ret = Asgn18_MarvellousNum.ChkPrime(i)

        if Ret == True:
            Sum = Sum + i

    return Sum

def main():
    Size = int(input("Enter number of elements : "))

    Data = []

    print("Enter elements : ") 

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Ret = ListPrime(Data)

    print("Addition of prime number is : ",Ret)

if __name__ == "__main__":
    main()               
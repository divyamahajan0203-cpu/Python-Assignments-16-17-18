def ListAddition(Data):
    Sum = 0

    for i in Data:
        Sum = Sum + i

    return Sum

def main():
    Size = int(input("Enter number of elements : "))

    Data = []

    print("Enter Elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No) 

    Ret = ListAddition(Data)

    print("Addition of all Elements is : ",Ret)

if __name__ == "__main__":
    main()           
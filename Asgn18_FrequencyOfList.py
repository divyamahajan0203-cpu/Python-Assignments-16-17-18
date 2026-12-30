def Frequency(Data,no):
    Count = 0

    for i in Data:
        if i == no:
            Count = Count + 1
    return Count

def main():
    Size = int(input("Enter number of elements : "))

    Data = []

    print("Enter elements : ")

    for i in range(Size):
        no = int(input())
        Data.append(no)

    Search = int(input("Enter elements to search : "))

    Ret = Frequency(Data, Search)

    print("Frequency is : ",Ret)

       

if __name__ == "__main__":
    main()              
              
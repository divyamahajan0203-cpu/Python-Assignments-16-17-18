def CountDidit(no):
    Count = 0

    while no > 0:
        no = no // 10
        Count = Count + 1

    return Count    

def main():
    Value = int(input("Enter Number : "))

    ret = CountDidit(Value)

    print("Number of Digits are : ",ret)

if __name__ == "__main__":
    main()    

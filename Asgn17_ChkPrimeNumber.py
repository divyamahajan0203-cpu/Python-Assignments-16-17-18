def ChkPrime(no):
    Count = 0

    for i in range(1,no + 1):
        if no % i == 0:
            Count = Count + 1

    if Count == 2:
        return True
    else:
        return False


def main():
    Value = int(input("Enter Number : "))

    Result = ChkPrime(Value)

    if Result == True:

        print("It is Prime Number")
    else:
        print("It is Not Prime Number")


if __name__ == "__main__":
    main()                        
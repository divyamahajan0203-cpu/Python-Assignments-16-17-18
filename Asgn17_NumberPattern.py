def Display(no):
    for i in range(no):
        for j in range(1, no + 1):
            print(j, end="\t")

        print()

def main():
    Result = int(input("Enter Number : "))

    Display(Result)


if __name__ == "__main__":
    main()                
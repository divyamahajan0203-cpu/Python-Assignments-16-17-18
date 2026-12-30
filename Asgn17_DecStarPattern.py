def Pattern(No):
    for i in range(No):
        for j in range(No - i):
            print("*", end="\t")

        print()


def main():
    Value = int(input("Enter Numnber : "))

    Pattern(Value)

if __name__ == "__main__":
    main()    
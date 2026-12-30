def ChkNum(no):
    if no % 5 == 0:
        return True
    else:
        return False

def main():
    
 no = int(input("Enter Number : ")) 

 Ret = ChkNum(no)
 print(Ret)

if __name__ == "__main__":
   main() 
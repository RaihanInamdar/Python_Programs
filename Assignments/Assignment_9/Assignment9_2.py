def ChkGreater(No1 , No2):
  if(No1 > No2):
    print(No1,"is greater")
  else:
    print(No2,"is greater")

def main():
  value1 = int(input("Enter First Number : "))
  value2 = int(input("Enter second number : "))

  Ans = ChkGreater(value1 , value2)

if __name__ == "__main__":
  main()


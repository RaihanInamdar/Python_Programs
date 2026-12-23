def SumDigits(No):

  iSum = 0

  while(No != 0):
    Digit = No % 10
    iSum = iSum + Digit

    No = No // 10
  return iSum
    


def main():
  value = int(input("Enter a number : "));

  Ans = SumDigits(value)

  print("Summation is : ",Ans)

if __name__ == "__main__":
  main()
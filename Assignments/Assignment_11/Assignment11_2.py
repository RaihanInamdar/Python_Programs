def CountDigit(No):
  iCount = 0
  while(No != 0):
    Digit = No % 10
    iCount = iCount + 1
    No = No // 10
    
  
  return iCount

def main():
  value = int(input("Enter a number :"))

  Ans = CountDigit(value)

  print("Number of digits are : ",Ans)


if __name__ == "__main__":
  main()  
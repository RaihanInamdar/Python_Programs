def digit(No):
  iDigit = 0
  iSum = 0
  while(No != 0):
    iDigit = No % 10
    iSum = iSum + iDigit
    No = No // 10

  return iSum
    
def main():
  Value = int(input("Enter a number : "))

  Ans = digit(Value)

  print("Addition of digits are : ",Ans)

if __name__ == "__main__":
  main()
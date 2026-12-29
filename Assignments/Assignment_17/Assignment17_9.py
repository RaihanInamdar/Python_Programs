def digit(No):
  iDigit = 0
  iCount = 0
  while(No != 0):
    iDigit = No % 10
    iCount = iCount + 1
    No = No // 10

  return iCount
    
def main():
  Value = int(input("Enter a number : "))

  Ans = digit(Value)

  print("Total digits are : ",Ans)

if __name__ == "__main__":
  main()
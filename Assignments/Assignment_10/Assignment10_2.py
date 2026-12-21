def Summation(No):
  iSum = 0

  for i in range(1 , No + 1):
    iSum = iSum + i

  return iSum 

def main():
  Value = int(input("Enter a number : "))

  Ans = Summation(Value)

  print("Summation is : ",Ans)

if __name__ == "__main__":
  main()
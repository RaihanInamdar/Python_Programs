def Factorial(No):
  iSum = 1
  for i in range ( 1 , No + 1):
      iSum = iSum * i

  return iSum

def main():
  Value = int(input("Enter number : "))

  Ans = Factorial(Value)

  print("Factorial is : ",Ans)

if __name__ == "__main__":
  main()
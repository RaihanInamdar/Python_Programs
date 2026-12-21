def Factorial(No):
  iFact = 1

  for i in range(1 , No + 1):
    iFact = iFact * i

  return iFact

def main():
  Value = int(input("Enter a number : "))

  Ans = Factorial(Value)

  print("Factorial is : ",Ans)

if __name__ == "__main__":
  main()
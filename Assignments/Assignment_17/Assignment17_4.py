def AddFact(No):
  iSum = 0
  for i in range(1 , No ):
    if(No % i) == 0:
      iSum = iSum + i

  return iSum

def main():
  Value = int(input("Enter number : "))

  Ans = AddFact(Value)

  print("Addition of factores is : ",Ans)

if __name__ == "__main__":
  main()
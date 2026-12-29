def Maximum(Elements):
  Max = Elements[0]
  for i in range(1 , len(Elements)):
    if(Elements[i] > Max):
      Max = Elements[i]

  return Max

def main():
  Data = []
  Size = int(input("Enter total elements you want to enter : "))

  print("Enter elements in the list :")
  for i in range(0 , Size):
    No = int(input())
    Data.append(No)

  Ans = Maximum(Data)

  print("Maximum number is : ",Ans)

if __name__ == "__main__":
  main()
def Minimum(Elements):
  Min = Elements[0]
  for i in range(1 , len(Elements)):
    if(Elements[i] < Min):
      Min = Elements[i]

  return Min

def main():
  Data = []
  Size = int(input("Enter total elements you want to enter : "))

  print("Enter elements in the list :")
  for i in range(0 , Size):
    No = int(input())
    Data.append(No)

  Ans = Minimum(Data)

  print("Minimum number is : ",Ans)

if __name__ == "__main__":
  main()
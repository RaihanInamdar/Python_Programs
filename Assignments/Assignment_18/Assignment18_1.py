def Addition(Elements):
  Add = 0
  for No in Elements:
    Add = Add + No

  return Add

def main():
  Data = []
  Size = int(input("Enter total elements you want to enter : "))

  print("Enter elements in the list :")
  for i in range(0 , Size):
    No = int(input())
    Data.append(No)

  Ans = Addition(Data)

  print("Addition is : ",Ans)

if __name__ == "__main__":
  main()
def Frequency(Elements , No):
  iCount = 0
  for i in Elements:
    if(i == No):
      iCount = iCount + 1

  return iCount

def main():
  Data = []

  Size = int(input("Enter total elements you want to enter : "))

  print("Enter elements in the list")
  for i in range(0 , Size):
    No = int(input())
    Data.append(No)

  Num = int(input("Enter Number you want to search frequency : "))

  Ans = Frequency(Data , Num)

  print("Frequency is : ",Ans)

if __name__ == "__main__":
  main()
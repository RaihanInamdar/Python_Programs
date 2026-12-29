from MarvellousNum import ChkPrime

def ListPrime(Elements):
  Add= 0

  for No in Elements:
    Num = ChkPrime(No)

    if(Num):
      Add = Add + No

  return Add

def main():
  Data = []

  Size = int(input("Enter total elements youwant to enter in list :"))

  print("Enter elements in the list : ")
  for i in range(0 , Size):
    No = int(input())
    Data.append(No)

  Result = ListPrime(Data)

  print("Addition is : ",Result)

if __name__ ==  "__main__":
  main()
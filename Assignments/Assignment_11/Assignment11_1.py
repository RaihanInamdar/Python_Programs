def Chkprime(No):
  for i in range(2 , int(No / 2)):
    if(No % i != 0):
      return True
    else:
      return False

def main():
  value = int(input("Enter a number :"))

  Ans = Chkprime(value)

  if(Ans == True):
    print("Number is  prime")

  else:
    print("Number is not prime")

if __name__ == "__main__":
  main()
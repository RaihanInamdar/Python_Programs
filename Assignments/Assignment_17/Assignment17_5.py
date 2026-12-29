def ChkPrime(No):
  if No < 2 :
    return False
  
  for i in range(2 , No):
    if(No % i ) == 0:
      return False

  return True

def main():
  Value = int(input("Enter first Number : "))

  Ans = ChkPrime(Value)

  if(Ans):
    print("It is prime number")
  else:
    print("Not a prime number")

if __name__ == "__main__":
  main()
ChkEven = lambda A : (A % 2) == 0

def main():
  A = int(input("Enter a number : "))

  Result = ChkEven(A)

  if(Result):
    print("Number is Even ")

  else:
    print("Number is odd")

if __name__ == "__main__":
  main()
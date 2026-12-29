ChkDivisibility = lambda A : (A % 5) == 0

def main():
  A = int(input("Enter a number : "))

  Result = ChkDivisibility(A)

  if(Result):
    print("Number is Divisible by 5")

  else:
    print("Number is Not Divisible by 5")

if __name__ == "__main__":
  main()
ChkOdd = lambda A : (A % 2) != 0

def main():
  A = int(input("Enter a number : "))

  Result = ChkOdd(A)

  if(Result):
    print("Number is Odd ")

  else:
    print("Number is Even")

if __name__ == "__main__":
  main()
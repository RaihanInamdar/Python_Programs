Min = lambda A , B : A if A < B else B

def main():
  A = int(input("Enter First Number : "))
  B = int(input("Enter Second Number : "))

  result = Min(A , B)
  if(result == A):
    print(f"{A} is Smaller")
  else:
    print(f"{B} is Smaller")

if __name__ == "__main__":
  main()
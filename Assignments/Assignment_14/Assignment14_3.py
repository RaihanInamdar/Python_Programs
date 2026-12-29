Max = lambda A , B : A if A > B else B

def main():
  A = int(input("Enter First Number : "))
  B = int(input("Enter Second Number : "))

  result = Max(A , B)
  if(result == A):
    print(f"{A} is bigger")
  else:
    print(f"{B} is bigger")

if __name__ == "__main__":
  main()
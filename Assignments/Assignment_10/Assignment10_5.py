def PrintOdd(No):
  for i in range(1 , No + 1):
    if(i % 2 == 1):
      print(i)

def main():
  Value = int(input("Enter a number : "))

  PrintOdd(Value)

if __name__ == "__main__":
  main()
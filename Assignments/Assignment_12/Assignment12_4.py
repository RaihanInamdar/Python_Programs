def Printnum(No):
  for i in range(1 , No + 1):
    print(i)

def main():
  value = int(input("Enter a number : "))

  Printnum(value)

if __name__ == "__main__":
  main()
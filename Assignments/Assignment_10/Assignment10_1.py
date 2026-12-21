def Table(No):
  for i in range(1 , 11):
    Tab = No * i
    print(Tab)

def main():
  Value = int(input("Enter a number : "))

  Table(Value)

if __name__ == "__main__":
  main()
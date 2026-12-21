def Cube(No):
  Cb = No * No * No
  return Cb

def main():
  Value = int(input("Enter a number : "))

  Ans = Cube(Value)

  print("Cube of the number is : ",Ans)

if __name__ == "__main__":
  main()


def ChkName(No):
  if (No % 2) == 1:
    return True
  else:
    return False

def main():
  Value = int(input("Enter a Number : "))

  Ans = ChkName(Value)

  if(Ans):
    print("Number is odd")
  else:
    print("Number is Even")


if __name__ == "__main__":
  main()
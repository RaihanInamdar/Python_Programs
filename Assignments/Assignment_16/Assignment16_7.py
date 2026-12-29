def ChkDivi(No):
  if(No % 5 ) == 0:
    return True

  else:
    return False

def main():
  Value = int(input("Enter Number : "))

  Ans = ChkDivi(Value)

  print(Ans)

if __name__ == "__main__":
  main()
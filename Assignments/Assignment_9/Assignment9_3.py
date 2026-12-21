def Square(No):
  Sq = No * No
  return Sq

def main():
  Value = int(input("Enter the number : "))

  Ans = Square(Value)
  print("Square is : ",Ans)

if __name__ == "__main__":
  main()
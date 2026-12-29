def Length(Name):
  return len(Name)

def main():

  Name = input("Enter a name : ")

  Ans = Length(Name)

  print("Length is : ",Ans)

if __name__ == "__main__":
  main()
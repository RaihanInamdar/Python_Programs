def CheckPerfect(No):
  result = 0
  for i in range(1 , No):
    if(No % i == 0):
      result = result + i

  if(No == result):
    return True
  else:
    return False
  
def main():
  Value = int(input("Enter a number : "))

  Ans = CheckPerfect(Value)

  if(Ans == True):
    print("Number is a perfect number")
  else:
    print("Number is not a perfect number")

if __name__ == "__main__":
  main()
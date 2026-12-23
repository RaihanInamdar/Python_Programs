def rev(no):
  iRev = 0
  iNum = no
  while(no != 0):
    digit = no % 10
    iRev = (iRev * 10) + digit
    no = no // 10

  if(iNum == iRev):
    return True
  else:
    return False

def main():
  value = int(input("Enter a  number : "))

  Ans = rev(value)

  if(Ans == True):
    print("Number is pallindrome")
  else:
    print("Number is not a pallindorme")



if __name__ == "__main__":
  main()
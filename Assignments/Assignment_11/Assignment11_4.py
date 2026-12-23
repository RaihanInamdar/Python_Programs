def rev(no):
  iRev = 0
  iNum = no
  while(no != 0):
    digit = no % 10
    iRev = (iRev * 10) + digit
    no = no // 10

  return iRev

def main():
  value = int(input("Enter a  number : "))

  Ans = rev(value)

  print("Reversse of the number is : ",Ans)


if __name__ == "__main__":
  main()
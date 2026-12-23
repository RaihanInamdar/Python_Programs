def Area(No1 , No2):
  result = 0.0
  result = No1 * No2

  return result

def main():
  Length = float(input("Enter the length : "))
  Breath = float(input("Enter the breadth : "))

  Ans = Area(Length , Breath)

  print("Area is : ",Ans)

if __name__ == "__main__":
  main()
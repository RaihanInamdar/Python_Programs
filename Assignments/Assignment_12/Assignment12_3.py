import Calclulator as cal

def main():
  Value1 = int(input("Enter first Number : "))
  Value2 = int(input("Enter second number : "))

  Ans = cal.Addition(Value1 , Value2)
  print("Addition is : ",Ans)

  Ans = cal.Substraction(Value1 , Value2)
  print("Substraction is : ",Ans)

  Ans = cal.Multiplication(Value1 , Value2)
  print("Multiplication is : ",Ans)

  Ans = cal.Division(Value1 , Value2)
  print("Division is : ",Ans)

if __name__ == "__main__":
  main()
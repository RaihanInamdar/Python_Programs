def Maximun(A , B , C):
  if((A > B) and (A > C)):
    return A
  elif((B > A) and (B > C)):
    return B
  else:
    return C

def main():
  A = int(input("Enter first number : "))
  B = int(input("Enter second number : "))
  C = int(input("Enter third number : "))

  Result = Maximun(A ,B ,C)

  if(Result == A):
    print("First number is maximum")
  elif(Result == B):
    print("Second number is maximum")
  else:
    print("Third number is maximum")

if __name__ == "__main__":
  main()
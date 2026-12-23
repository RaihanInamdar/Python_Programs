def Area(radius):
  Pi = 3.14
  result = Pi * radius * radius

  return result

def main():
  radius = float(input("Enter the radius of the circle : "))

  Ans = Area(radius)

  print("Area of the circle is : ",Ans)

if __name__ == "__main__":
  main()
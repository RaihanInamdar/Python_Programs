def Display(No):
  for i in range(1 , No + 1):
    for j in range( 1 , No +1):
      if((i > j) or (i == j)):
        print(j , end= "\t")

    print()

def main():
  value = int(input("Enter a number "))

  Display(value)

if __name__ == "__main__":
  main()
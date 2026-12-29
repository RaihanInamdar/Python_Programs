from FilterMapReduceX import *

Square = lambda A : A ** 2

def main():
  Data = [2 , 3 , 4 , 5, 6]

  Ans = list(mapX(Square , Data))

  print(Ans)

if __name__ == "__main__":
  main()  
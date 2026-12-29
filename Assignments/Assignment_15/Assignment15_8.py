from FilterMapReduceX import *

Divisible = lambda A : ((A % 3) == 0) and ((A % 5) == 0)

def main():
  Data = [ 1 , 5 , 8 , 10 , 15 , 30 , 14]

  FData = list(filterX(Divisible , Data))

  print(FData)

if __name__ == "__main__":
  main()
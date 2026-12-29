from FilterMapReduceX import *

Max = lambda A , B : A if (A < B) else B

def main():
  Data = [2 , 5, 7, 1, 20 , 3 , 4]

  FData = reduceX(Max , Data)

  print(FData)

if __name__ == "__main__":
  main()

  
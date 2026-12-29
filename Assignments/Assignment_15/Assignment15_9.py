from FilterMapReduceX import *

Multi = lambda A , B : A * B

def main():
  Data = [1,2,3,4,5,6,7,8]

  RData = reduceX(Multi , Data)

  print(RData)

if __name__ == "__main__":
  main()
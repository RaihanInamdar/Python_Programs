from FilterMapReduceX import *

Even = lambda A : (A % 2) == 0

def main():
  Data = [1,2,3,4,5,6,7,8,9]

  Result = list(filterX(Even , Data))

  print(Result)

if __name__ == "__main__":
  main()
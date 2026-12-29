from FilterMapReduceX import *

Count = lambda A : ((A % 2 ) == 0)

def main():
  Data = [1,2,3,4,5,6,7,8,9]

  FData = list(filterX(Count , Data))

  print(f"Count is : {len(FData)}")

if __name__ == "__main__":
  main()
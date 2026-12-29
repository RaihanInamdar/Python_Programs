from FilterMapReduceX import *

Addition = lambda A , B : A + B

def main():

  Data = [1 ,2 ,3 , 4 ,5 , 6 , 7]

  RData = reduceX(Addition , Data)

  print("Addition is : ", RData)

if __name__ == "__main__":
  main()
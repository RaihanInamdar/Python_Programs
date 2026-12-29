from FilterMapReduceX import *

Length = lambda A : len(A) > 5

def main():
  Data = ["Raihan" , "Ayaan" , "Om" , "Nitin" , "Saniya"]

  Fdata = list(filterX(Length , Data))

  print(Fdata)


if __name__ == "__main__":
  main()
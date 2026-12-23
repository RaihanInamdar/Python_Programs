def DisplayGrade(No):
  if(No <= 100 and No >= 75):
    print("Distinction")
  elif(No < 75 and No >= 60):
    print("First Class")
  elif(No < 60 and No >=50):
    print("Second class")
  elif(No < 50 and No > 0):
    print("Fail")
  else:
    print("invalid Marks")

def main():
  Marks = int(input("Enter you Marks : "))

  DisplayGrade(Marks)

if __name__ == "__main__":
  main()
def vowel(val):
  if((val == 'a') or (val == 'e') or 
     (val == 'i') or (val == 'o') or 
     (val == 'u') or 
     (val == 'A') or (val == 'E') or 
     (val == 'I') or (val == 'O') or 
     (val == 'U')):
    return True
  else:
    return False


def main():
  value = input("Enter a Character : ")

  Ans = vowel(value)

  if(Ans == True):
    print("It is a vowel")
  else:
    print("It is not a vowel")
if __name__ == "__main__":
  main()
def filterX(Task , Elements):
  Result = []

  for No in Elements:
    Ret = Task(No)

    if Ret :
      Result.append(No)

  return Result

def mapX(Task , Elements):
  Result = []

  for No in Elements:
    Ret = Task(No)           

    Result.append(Ret)

  return Result


def reduceX(Task , Elements):
  Ret = Elements[0]

  for No in range(1 , len(Elements)):
    Ret = Task(Ret , Elements[No])

  return Ret
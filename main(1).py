import random

def choicefunction():
    global a
    global b
    global c
    a = random.randint(1, 9)
    b = random.randint(1, 9)
    c = random.randint(1, 9)

choicefunction()

while a == b or b == c or a == c:
  choicefunction()

global x
x = 1

global t

print("Ender your tries")
t = int(input())

while x < t + 1 :
  z = 0
  y = 0
  
  print(f"Enter three guesses, {x} tries")
  d = int(input())
  e = int(input())
  f = int(input())

  if d == a:
    y += 1
  elif d == b:
    z += 1
  elif d == c:
    z += 1
  if e == b:
    y += 1
  elif e == a:
    z += 1
  elif e == c:
    z += 1
  if f == c:
    y += 1
  elif f == b:
    z += 1
  elif f == a:
    z += 1

  if y == 3 and z == 0:
    print(f"You won in {x} tries")
    quit()
  else:
    print(f"You found {y} right numbers in the right position and {z} right numbers in the wrong position") 
    x += 1

print(f"Loser {a}, {b}, {c} were the rigth numbers")
quit()
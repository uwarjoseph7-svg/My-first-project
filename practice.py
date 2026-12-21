import random

NUM1 = random.randint(1,10)
NUM2 = random.randint(1,10)

def main():
  print(-----Welcome to Addition-----)
  user_answer = int(input(f"What is {NUM1} + {NUM2}? "))
  answer = NUM1 + NUM2
  print(answer)


if __name__ == '__main__':
  main()
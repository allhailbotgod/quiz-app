# CODE BY BOTGODJAY

import json
import random as rd

with open("quiz.json", "r") as file:
  data = json.load(file)

stop_game = False

print("Welcome!\nReady to test your brainpower?\nEach question has 4 options.\nEnter the letter of your choice for each question.\nLet's see how smart you are!")
print("\nChoose difficulty level!\n")
print("\n1. Easy\n2. Medium\n3. Hard\n")

try:
  user_difficulty = int(input("==> "))

  try:
    intent_answer = int(input("\nHow many questions do you want this quiz to have?\n\n==> "))

  except KeyboardInterrupt:
    print("\nProgram stopped by user!")

  except ValueError:
    print("\nInvalid input\n\nProgram end")


  try:
    if intent_answer > len(data["easy"]) or intent_answer > len(data["medium"]) or intent_answer > len(data["hard"]):
      print(f"\nYour value: '{intent_answer}' is greater than the number of questions available!")
      print("\nProgram end")

    else:

      opt = ["A", "B", "C", "D"]
      option_map = {}

      count = 0
      actual_score = 0

      if user_difficulty == 1:
        questions = rd.sample(data["easy"], intent_answer)

      elif user_difficulty == 2:
        questions = rd.sample(data["medium"], intent_answer)

      elif user_difficulty == 3:
        questions = rd.sample(data["hard"], intent_answer)

      else:
        print("\nOption not found!")

      while count < intent_answer and not stop_game:
        for q in questions:
          print(f"\n{count + 1}. {q["question"]}")

          options = rd.sample(q["options"], 4)

          for o in range(len(options)):
            option_map[opt[o]] = options[o]
            
          for key, value in option_map.items():
            print(f"{key}. {value}")

          user_answer = str(input("\nYour answer (A/B/C/D): ")).upper().strip()

          if user_answer == "":
            print("\nYou must enter something! Try again.")
            stop_game = True
            break
            
          else:
            try:
              if option_map[user_answer] == q["correctAnswer"]:
                actual_score = actual_score + 1

            except ValueError:
              print("\nInvalid input!\n\nProgram end")
              break
            
            except KeyError:
              print("\nOption does not exist!\n\nProgram end")
              break

            except KeyboardInterrupt:
              print("\n\nProgram stopped by user!")
              break

          count += 1

      total_score = f"{round((actual_score / intent_answer) * 100)}%"
      print(f"\nQuiz End\nYour score: {total_score}")

      if ((actual_score / intent_answer) * 100) > 50:
        print("Congratulations!")

      else:
        print("You can do better next time!")

  except KeyboardInterrupt:
    print("\n\nProgram stopped by user!")

  except NameError:
    print("\nInvalid input\n\nProgram end")

except KeyboardInterrupt:
  print("\nProgram stopped by user!\n")

except ValueError:
  print("\nInvalid input\n\nProgram end")
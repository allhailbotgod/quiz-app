# CODE BY BOTGODJAY

import json
import random as rd

with open("quiz.json", "r") as file:
  data = json.load(file)

print("Welcome!\nReady to test your brainpower?\nEach question has 4 options.\nEnter the letter of your choice for each question.\nLet's see how smart you are!")

try:
  intent_answer = int(input("\nHow many questions do you want this quiz to have?\n\n==> "))

except KeyboardInterrupt:
  print("\nProgram stopped by user!")

except ValueError:
  print("\nInvalid input\n\nProgram end")


try:
  if intent_answer > len(data["quiz"]):
    print(f"\nYour value: '{intent_answer}' is greater than the number of questions available!")
    print("\nProgram end")

  else:

    opt = ["A", "B", "C", "D"]
    option_map = {}

    count = 0
    actual_score = 0

    questions = rd.sample(data["quiz"], intent_answer)

    while count < intent_answer:
      for q in questions:
        print(f"\n{count + 1}. {q["question"]}")

        options = rd.sample(q["options"], 4)

        for o in range(len(options)):
          option_map[opt[o]] = options[o]
          
        for key, value in option_map.items():
          print(f"{key}. {value}")

        user_answer = str(input("\nYour answer (A/B/C/D): ")).upper()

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
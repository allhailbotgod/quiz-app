# CODE BY BOTGODJAY

import json
import random as rd
import threading as td
import time

# Load Quiz Questions
with open("quiz.json", "r") as file:
    data = json.load(file)

user_answer = None
session_stop_event = td.Event()

# Timer function for stopping the game if player chooses to be timed per question
def question_timer(limit, stop_event):
  finished = stop_event.wait(timeout=limit)
  if not finished:
      print("\nTime's up for this question!\nPress the 'ENTER' key!")
      stop_event.set()

# Timer function for stoppig the game if player chooses to be timed per session
def session_timer(limit, stop_event):
  finished = stop_event.wait(timeout=limit)
  if not finished:
      print("\nSession time's up! Quiz will end automatically.\nPress the 'ENTER' key!")
      stop_event.set()

# Introduction
print("Welcome!\nReady to test your brainpower?\nEach question has 4 options.\nEnter the letter of your choice for each question.\nTHIS IS A TIME-BASED QUIZ!\nLet's see how smart you are!")

# Get player's timer preference
try:
  user_timer = int(input("\nSet how you want to be timed:\n\n1. Per Question\n2. Per Session\n\n==> "))
except (ValueError, KeyboardInterrupt):
  print("\nInvalid input or stopped by user.\nProgram end")
  exit()

# Getting player's preferred difficulty
print("\nChoose difficulty level!")
print("\n1. Easy\n2. Medium\n3. Hard\n")
try:
  user_difficulty = int(input("==> "))
except (ValueError, KeyboardInterrupt):
  print("\nInvalid input or stopped by user.\nProgram end")
  exit()

# Get the number of questions player wishes to answer
try:
  intent_answer = int(input("\nHow many questions do you want this quiz to have?\n\n==> "))
except (ValueError, KeyboardInterrupt):
  print("\nInvalid input or stopped by user.\nProgram end")
  exit()

# Time Limits per question
time_limit_per_question = {
    1: 7,
    2: 10,
    3: 15
    }

# Function for setting Time Limits per session after getting difficulty and number of questions from player
def get_time_limit_per_session(difficulty, questions):
  lists = {
    1: [(10, 180), (20, 360), (30, 540), (40, 720), (50, 900), (float('inf'), 1080)],
    2: [(10, 300), (20, 600), (30, 900), (40, 1200), (50, 1500), (float('inf'), 1800)],
    3: [(10, 600), (20, 1200), (30, 1800), (40, 2400), (50, 3000), (float('inf'), 3600)]
  }
  for max_q, t in lists[difficulty]:
    if questions <= max_q:
      return t

# --------------------------------
if user_timer == 1:
  timer_mode = "question"
  time_limit = time_limit_per_question.get(user_difficulty, 0)

  if user_difficulty == 1:
    print(f"\nTiming Mode: {timer_mode.upper()}\nDifficulty: 'EASY'\nTime per Question: '{time_limit_per_question.get(user_difficulty)} SECONDS'")
    time.sleep(5)

  elif user_difficulty == 2:
    print(f"\nTiming Mode: {timer_mode.upper()}\nDifficulty: 'MEDIUM'\nTime per Question: '{time_limit_per_question.get(user_difficulty)} SECONDS'")
    time.sleep(5)

  else:
    print(f"\nTiming Mode: {timer_mode.upper()}\nDifficulty: 'HARD'\nTime per Question: '{time_limit_per_question.get(user_difficulty)} SECONDS'")
    time.sleep(5)

elif user_timer == 2:
  timer_mode = "session"
  time_limit = get_time_limit_per_session(user_difficulty, intent_answer)

  if user_difficulty == 1:
    print(f"\nTiming Mode: {timer_mode.upper()}\nDifficulty: 'EASY'\nTotal Time: '{get_time_limit_per_session(user_difficulty, intent_answer)} SECONDS'")
    time.sleep(5)

  elif user_difficulty == 2:
    print(f"\nTiming Mode: {timer_mode.upper()}\nDifficulty: 'MEDIUM'\nTotal Time: '{get_time_limit_per_session(user_difficulty, intent_answer)} SECONDS'")
    time.sleep(5)

  else:
    print(f"\nTiming Mode: {timer_mode.upper()}\nDifficulty: 'HARD'\nTotal Time: '{get_time_limit_per_session(user_difficulty, intent_answer)} SECONDS'")
    time.sleep(5)

else:
  print("\nOption not found!\nProgram end")
  exit()

# Checking if the number of questions player sets is more than what we have
if intent_answer > len(data["easy"]) or intent_answer > len(data["medium"]) or intent_answer > len(data["hard"]):
  print(f"\nYour value: '{intent_answer}' is greater than the number of questions available!\nProgram end")
  exit()

# Picking random unique questions to avoid repetitions
if user_difficulty == 1:
  questions = rd.sample(data["easy"], intent_answer)

elif user_difficulty == 2:
  questions = rd.sample(data["medium"], intent_answer)

elif user_difficulty == 3:
  questions = rd.sample(data["hard"], intent_answer)

else:
  print("\nOption not found!\nProgram end")
  exit()

# Threading so timer can run concurrently while player is well.... playing
if timer_mode == "session":
  session_timer_thread = td.Thread(target=session_timer, args=(time_limit, session_stop_event))
  session_timer_thread.start()

opt = ["A", "B", "C", "D"]
option_map = {}
actual_score = 0
count = 0

# The actual game logic
while count < intent_answer:
  if timer_mode == "session" and session_stop_event.is_set():
    break

  q = questions[count]
  user_answer = None

  print(f"\n{count + 1}. {q['question']}")

  options = rd.sample(q["options"], 4)
  
  for i in range(4):
    option_map[opt[i]] = options[i]

  for key, value in option_map.items():
    print(f"{key}. {value}")

  if timer_mode == "question":
    stop_event = td.Event()
    timer_thread = td.Thread(target=question_timer, args=(time_limit, stop_event))
    timer_thread.start()

    try:
      user_answer = input("\nYour answer (A/B/C/D): ").upper().strip()
      stop_event.set()  # User answered, stop timer
    except EOFError:
      user_answer = None
      stop_event.set()

    timer_thread.join()
  else:
    try:
      user_answer = input("\nYour answer (A/B/C/D): ").upper().strip()
    except EOFError:
      user_answer = None

  if user_answer and option_map.get(user_answer) == q["correctAnswer"]:
    actual_score += 1

  count += 1

if timer_mode == "session":
  session_stop_event.set()
  session_timer_thread.join()

# Scoring the player
total_score = f"{round((actual_score / intent_answer) * 100)}%"

print(f"\nQuiz End\nYour score: {total_score}")

if (actual_score / intent_answer) * 100 >= 50:
  print("Congratulations!")
else:
  print("You can do better next time!")
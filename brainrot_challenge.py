# Brainrot Quiz
# A game where the player completes 12 viral TikTok memes.

print("Welcome to the Brainrot Challenge!")
print("Before you start, please answer the following questions.\n")

name = input("Enter your name: ")
age = int(input("Age: "))
time_spent = float(input("How much time do you spend on TikTok each day (hours): "))

score = 0

print("\nLet's now move to the test!")
print("Complete the following sentences by filling in the blanks.\n")

correct_answers = [
    "empire",
    "seven",
    "mindful",
    "spanish",
    "finance",
    "aura",
    "release them",
    "vietnam",
    "nina",
    "50 pounds",
    "diabeto",
    "cupcake"
]

user_answer = []

questions = [
    "My Roman _____",
    "Six _____",
    "Very demure, very _____",
    "English or _____",
    "I'm looking for a man in _____",
    "Negative 1000 _____",
    "One, two, one, two, three, _____!",
    "I hate _____! Lily, we don't hate...",
    "Who's the leader here? _____",
    "Nothing beats a Jet2 holiday, and right now you can save _____",
    "Mama, may I have cookie? No, _____! Roll back to kitchen.",
    "I like you, have a _____"
]

# Collect the user's answers
for q in questions:
    ans = input(q + ": ")
    user_answer.append(ans)

# Compare the user's answers with the correct answers
for i in range(len(questions)):
    user_clean = user_answer[i].strip().lower()
    correct_answers_clean = correct_answers[i].strip().lower()

    if user_clean == correct_answers_clean:
        score += 1

# Display the final score
print(f"\nSo {name}, you scored {score} out of {len(questions)}!")

# Severe brainrot
if score >= 10:
    print("My verdict: Your brain is officially cooked.")

    if age < 25:
        print("Don't worry, you're still young. Rehabilitation is possible.")
    else:
        print(f"At your big age of {age}? I'm afraid it's too late.")

# Moderate brainrot
elif score > 5:
    print("My verdict: The brainrot is spreading, but there's still hope.")

    if age < 25:
        print("Delete the app before it's too late.")
    else:
        print(f"You're {age}. Don't you have bills to pay?")

# Little to no brainrot
else:
    print("My verdict: Congratulations! Your brain is still functioning.")

    if age < 25:
        print(f"Only {age} and already immune to brainrot? You give me hope.")
    else:
        print("A responsible adult with a functioning brain. A rare species.")

# Screen time verdict
if time_spent >= 5:
    print("These apps should start paying you a salary.")
elif time_spent >= 3:
    print("At this point, scrolling is your part-time job.")
elif time_spent >= 1:
    print("The algorithm is slowly getting to you.")
else:
    print("Congratulations on having a life outside these apps.")
question2 = "Name An Animal That You See More Of In The City. "
ans2 = ['rat', 'pigeon', 'cat','fox']
print(ans2)
guess2 = []
print(question2)
counter = 0

while counter <3:
    guess = input("Please enter your guess ").strip().lower()
    counter+=1
    if guess in guess2:
        print(" Already guessed.")
    elif guess in ans2:
        print(f" {guess} is one of the answers")
        guess2.append(guess)
    else:
        print(f"{guess} is not one of the answers")
    if counter <3:
        print("guesses left = " + str(3-counter))

print(guess2)
# Quiz exercise: multiple-choice questions stored in a list of dictionaries.
# Goal: practice dictionaries, lists, enumerate() and input validation.

questions = [
    {
        "question": "What is 2 + 2?",
        "options": ["1", "3", "4", "5"],
        "answer": "4",
    },
    {
        "question": "What is 5 * 5?",
        "options": ["25", "55", "10", "51"],
        "answer": "25",
    },
    {
        "question": "What is 10 / 2?",
        "options": ["4", "5", "2", "1"],
        "answer": "5",
    },
]

correct = 0
for item in questions:
    print(item["question"])
    # enumerate() returns (position, value) pairs
    for position, option in enumerate(item["options"]):
        print(f"{position}) {option}")
        if option == item["answer"]:
            correct_position = position

    reply = input("Choose an option: ")

    if not reply.isdigit():
        print("Numbers only!")
        break

    choice = int(reply)
    last_option = len(item["options"]) - 1
    if choice < 0 or choice > last_option:
        print(f"Only options 0 to {last_option}!")
    elif choice == correct_position:
        correct += 1
        print("Correct!")
    else:
        print("Wrong answer.")

print(f"TOTAL: {correct}/{len(questions)}")

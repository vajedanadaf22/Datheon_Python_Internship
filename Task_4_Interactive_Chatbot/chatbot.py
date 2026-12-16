
import json
import re


def load_faqs():
    try:
        with open("faq.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        print("Error: FAQ file not found!")
        return None
    except json.JSONDecodeError:
        print("Error: Invalid JSON format!")
        return None


def normalize_input(user_input):
    return re.sub(r"\s+", " ", user_input.lower().strip())


def get_response(user_input, data):
    message = normalize_input(user_input)

    # Exit commands
    if re.search(r"\b(bye|exit|quit)\b", message):
        return "Goodbye! Have a great day!", True

    # Greeting detection
    for greeting in data["greetings"]:
        if re.search(r"\b" + re.escape(greeting) + r"\b", message):
            return "Hello! Welcome to customer support. How can I help you?", False

    # Multiple FAQ matching
    matched_answers = []

    for faq in data["faqs"]:
        keywords = re.findall(r"\b[a-z]+\b", faq["question"].lower())

        common_words = {
            "what", "are", "your", "how", "do", "i",
            "when", "will", "my", "the", "is", "of"
        }

        for word in keywords:
            if word not in common_words and re.search(
                r"\b" + re.escape(word) + r"\b", message
            ):
                if faq["answer"] not in matched_answers:
                    matched_answers.append(faq["answer"])
                break

    if matched_answers:
        return "\n".join(matched_answers), False

    return "Sorry, I did not understand your question. Please ask about business hours, project submission, or certificates.", False


def main():
    data = load_faqs()

    if data is None:
        return

    print("===== Welcome to Customer Support Chatbot =====")
    print("Type 'bye', 'exit', or 'quit' to close the chatbot.")

    while True:
        user_input = input("\nYou: ")

        if not user_input.strip():
            print("Bot: Please enter a message.")
            continue

        response, should_exit = get_response(user_input, data)

        print("Bot:", response)

        if should_exit:
            break


if __name__ == "__main__":
    main()

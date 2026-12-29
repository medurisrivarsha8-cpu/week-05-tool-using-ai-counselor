"""Run the fictional campus counselor from the terminal."""
from agent import answer_question

def main():
    print("Campus AI Counselor (type 'exit' to stop)")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit"}:
            print("Counselor: Goodbye!")
            break
        result = answer_question(question)
        print("Counselor:", result["answer"])
        print(f'(read-only tool calls: {result["tool_calls"]})')

if __name__ == "__main__":
    main()

from supervisor import supervisor

def main():
    print("Multi-Agent Workflow — Researcher + Writer + Critic")
    print("Type 'quit' to exit\n")

    while True:
        topic = input("You: ").strip()

        if not topic:
            continue
        if topic.lower() == "quit":
            print("Goodbye!")
            break

        research, draft, feedback = supervisor(topic)

        print("\n" + "="*50)
        print("FINAL ARTICLE:")
        print("="*50)
        print(draft)
        print("\n" + "="*50)
        print("CRITIC FEEDBACK:")
        print("="*50)
        print(feedback)

if __name__ == "__main__":
    main()
from agents import researcher, writer, critic

def extract_score(feedback):
    for line in feedback.split("\n"):
        if "SCORE:" in line:
            try:
                score = line.split("SCORE:")[1].strip()
                return int(score.split("/")[0].strip())
            except:
                return 0
    return 0

def supervisor(topic):
    print("\n[Researcher is working...]\n")
    research = researcher(topic)
    print(research)

    print("\n[Writer is working...]\n")
    draft = writer(topic, research)
    print(draft)

    print("\n[Critic is reviewing...]\n")
    feedback = critic(draft)
    print(feedback)

    score = extract_score(feedback)
    print(f"\n[Critic score: {score}/10]")

    if score < 7:
        print("\n[Score below 7 — sending back to Writer for revision...]\n")
        revised_draft = writer(topic, research + "\n\nCritic Feedback:\n" + feedback)
        print(revised_draft)

        print("\n[Critic is re-reviewing the revised draft...]\n")
        final_feedback = critic(revised_draft)
        print(final_feedback)

        final_score = extract_score(final_feedback)
        print(f"\n[Final score after revision: {final_score}/10]")

        return research, revised_draft, final_feedback

    return research, draft, feedback
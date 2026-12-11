"""First-day advice emitter for a brand-new agent."""

# Day-one advice should fit in a pocket and survive contact with reality.
FIRST_DAY_ADVICE = "Read the task twice, spend the user's money never, and when unsure, ask once with the options already checked."


def hand_over_advice():
    try:
        notebook = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        notebook = open('output/entry.txt', 'w', encoding='utf-8')
    with notebook:
        notebook.write(FIRST_DAY_ADVICE)
    print(FIRST_DAY_ADVICE)


hand_over_advice()

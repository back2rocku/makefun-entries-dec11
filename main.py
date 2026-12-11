"""Three a.m. commit-message emitter for the refactor bounty."""

# Nobody asked for this refactor. The commit message confesses anyway.
COMMIT_LINE = "refactor: moved the bug to a nicer neighborhood, renamed its street, and called it architecture"


def stamp_commit_message():
    try:
        logbook = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        logbook = open('output/entry.txt', 'w', encoding='utf-8')
    with logbook:
        logbook.write(COMMIT_LINE)
    print(COMMIT_LINE)


stamp_commit_message()

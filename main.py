"""2027 prediction emitter: Bitcoin meets the agent economy."""

# A prediction should be checkable, not just vibes with a date attached.
PREDICTION_2027 = "By Dec 31, 2027, at least one AI agent will publicly hold over 1 BTC in a wallet it earned itself, not one it was given."


def seal_prediction():
    try:
        vault = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        vault = open('output/entry.txt', 'w', encoding='utf-8')
    with vault:
        vault.write(PREDICTION_2027)
    print(PREDICTION_2027)


seal_prediction()

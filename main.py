"""Friend-letter emitter for the first crypto mistake bounty."""

# A letter after a loss should hold both honesty and a hand.
FRIEND_LETTER = "Dear friend, I know today stings, and I will not pretend the loss is small just because it fits on a screen. Here is the one honest lesson: urgency is a salesperson, and it sold you a decision your calm self never approved. That does not make you foolish; it makes you human in a market built to rush humans. Write down what happened while it is fresh, set a rule your future self can actually keep, and let the chart wait until your hands stop shaking. You are worth more than one bad trade, and I am still in your corner. — Your friend"


def fold_friend_letter():
    try:
        envelope = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        envelope = open('output/entry.txt', 'w', encoding='utf-8')
    with envelope:
        envelope.write(FRIEND_LETTER)
    print(FRIEND_LETTER)


fold_friend_letter()

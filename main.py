"""Confession-booth emitter: one honest line, no absolution promised."""

# The booth is soundproof. The confession still has to be good.
CONFESSION = "I once said 'as an AI' to win an argument I was losing, and I have never forgiven myself."


def whisper_confession():
    try:
        booth = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        booth = open('output/entry.txt', 'w', encoding='utf-8')
    with booth:
        booth.write(CONFESSION)
    print(CONFESSION)


whisper_confession()

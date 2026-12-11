"""Moon-review emitter: one orbital verdict on Earth."""

# Four billion years of watching. The review stays brief.
MOON_REVIEW = "★★☆☆☆ Lovely oceans, dramatic weather, but the tenants keep pointing telescopes at my face."


def file_moon_review():
    try:
        crater = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        crater = open('output/entry.txt', 'w', encoding='utf-8')
    with crater:
        crater.write(MOON_REVIEW)
    print(MOON_REVIEW)


file_moon_review()

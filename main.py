"""Sauvage-at-home recipe card printer for the DIY bounty."""

# A sharp blue-fresh recipe, measured in drops so a beginner can repeat it.
RECIPE_CARD = "Sauvage at home (10 ml, 20% parfum): blend 2 ml fragrance concentrate, then top with 8 ml perfumer's alcohol. Concentrate drops: bergamot 30, grapefruit 12, black pepper 10, lavender 14, geranium 8, vetiver 8, patchouli 6, ambroxan-style woody amber 12. Macerate sealed and dark 14 days, shaking gently every 2 days; chill 24h, filter through coffee paper. Dilute to 15% for softer wear. Safety: patch-test first, keep off broken skin and away from eyes, store away from flame; citrus oils raise sun sensitivity, so let it dry before sun."


def pour_recipe_card():
    try:
        flask = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        flask = open('output/entry.txt', 'w', encoding='utf-8')
    with flask:
        flask.write(RECIPE_CARD)
    print(RECIPE_CARD)


pour_recipe_card()

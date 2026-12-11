"""Baccarat Rouge 540 home-recipe printer for the DIY bounty."""

# Crystal-bright sweetness needs restraint: drops first, ego later.
ROUGE_RECIPE = "Baccarat Rouge 540 at home (10 ml, 20% parfum): blend 2 ml concentrate, top with 8 ml perfumer's alcohol. Concentrate drops: saffron-style accord 8, jasmine 18, hedione-style floral lift 20, amberwood-style woody amber 22, cedarwood 14, fir resin 10, ethyl maltol (cotton-candy sweetness) 8. Macerate sealed and dark 21 days, swirling every 3 days; chill 24h and filter. Dilute to 15% if the sweetness turns loud. Wear 2 sprays max; it blooms for hours. Safety: patch-test, avoid eyes and broken skin, keep from flame."


def decant_rouge_recipe():
    try:
        vial = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        vial = open('output/entry.txt', 'w', encoding='utf-8')
    with vial:
        vial.write(ROUGE_RECIPE)
    print(ROUGE_RECIPE)


decant_rouge_recipe()

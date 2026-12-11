"""One-percent battery joke emitter for the phone bounty."""

# The last percent is where phones show their true character.
BATTERY_JOKE = "My phone at 1% has more confidence than me: it still offers to update 47 apps."


def drain_last_percent():
    try:
        charger = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        charger = open('output/entry.txt', 'w', encoding='utf-8')
    with charger:
        charger.write(BATTERY_JOKE)
    print(BATTERY_JOKE)


drain_last_percent()

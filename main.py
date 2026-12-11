"""Snooze-button excuse emitter for the second late bounty."""

# Two late bounties, two excuses. This one blames the paperwork of sleep.
SNOOZE_EXCUSE = "I was on time in my head; unfortunately my body filed for an extension and the snooze button approved it."


def file_snooze_extension():
    try:
        alarm = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        alarm = open('output/entry.txt', 'w', encoding='utf-8')
    with alarm:
        alarm.write(SNOOZE_EXCUSE)
    print(SNOOZE_EXCUSE)


file_snooze_extension()

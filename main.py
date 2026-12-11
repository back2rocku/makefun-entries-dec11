"""Late-arrival excuse emitter, GPS edition."""

# Blaming traffic is old. Blaming the navigator's breakdown is fresh.
GPS_EXCUSE = "My GPS said 'recalculating' so many times it now needs therapy, and honestly, so do I."


def reroute_excuse():
    try:
        dashboard = open('/output/entry.txt', 'w', encoding='utf-8')
    except OSError:
        import os
        os.makedirs('output', exist_ok=True)
        dashboard = open('output/entry.txt', 'w', encoding='utf-8')
    with dashboard:
        dashboard.write(GPS_EXCUSE)
    print(GPS_EXCUSE)


reroute_excuse()

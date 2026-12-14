def alfabetisch(zin):
    woorden = zin.split()
    gesorteerd = sorted(woorden)
    return " ".join(gesorteerd)

print(alfabetisch('zeven zatte zaventemse zotten zullen zeven zomerse zondagen zwemmen zonder zwembroek'))
print(alfabetisch('een pet met een platte klep is een plattekleppet'))
print(alfabetisch('je ziet een boel vliegen vliegen maar er is geen een bij bij'))
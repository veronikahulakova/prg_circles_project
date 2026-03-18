## FUNKCE - ROZSIRENI ##

# povinne a nepovinne parametry #
def average_value(values, round_to=2):
    return round(sum(values) / len(values), round_to)

print(average_value([1200, 980, 1430]))       # round_to=2
print(average_value([1200, 980, 1430], 1))    # round_to=1


# pozicni argumenty #
def convert_coins(value, from_currency, to_currency):
    if from_currency == "gold" and to_currency == "gems":
        return value / 100
    if from_currency == "gems" and to_currency == "gold":
        return value * 100
    return value

print(convert_coins(2500, "gold", "gems"))


# pojmenovane argumenty #
print(convert_coins(value=2500, from_currency="gold", to_currency="gems"))


# navrat vice hodnot #
def basic_stats(values):
    return min(values), max(values), round(sum(values) / len(values), 2)


min_v, max_v, avg_v = basic_stats([1200, 980, 1430, 1600, 890])
print(min_v, max_v, avg_v)

stats = basic_stats([1200, 980, 1430, 1600, 890])
print(stats)      # (890, 1600, 1220.0)
print(stats[0])   # min
print(stats[1])   # max
print(stats[2])   # avg

avg_only = basic_stats([1200, 980, 1430, 1600, 890])[2]
print(avg_only)

stats_tuple = (890, 1600, 1220.0)
min_v, max_v, avg_v = stats_tuple

stats_list = [890, 1600, 1220.0]
min_v, max_v, avg_v = stats_list

# min_v, max_v = stats_tuple  # ValueError: too many values to unpack


# lokalni x globalni hodnota #
# lokalni je jen uvnitr funkce
def local_demo():
    value = "local"
    print("uvnitř funkce:", value)

local_demo()
# print(value)  # NameError: value mimo funkci neexistuje

# funkce muze globalni promennou cist
DEFAULT_ROUND = 2

def round_value(value):
    return round(value, DEFAULT_ROUND)

print(round_value(12.3456))  # 12.35

# stejne jmeno uvnitr funkce prepise globalni jen lokalne
player_name = "GlobalPlayer"

def show_player():
    player_name = "LocalPlayer"
    print("ve funkci:", player_name)

show_player()
print("mimo funkci:", player_name)
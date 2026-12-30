from .Data import ENEMIES

HALLOWEEN_TOWN_VERSION = " (Halloween Town)"
WORLD_NUMBERS = {
    "dh": 0,
    "di": 1,
    "tw": 3,
    "aw": 4,
    "tz": 5,
    "al": 8,
    "lm": 9,
    "nm": 10,
    "he": 11,
    "pi": 12,
    "pp": 13,
    "pc": 15,
    "ew": 16,
}

HEARTLESS = [name for name, enemy in ENEMIES.items() if enemy.can_be_a_replacement and not enemy.is_boss]
BOSSES = [name for name, enemy in ENEMIES.items() if enemy.can_be_a_replacement and enemy.is_boss]


def has_right_version(old_enemy, new_enemy):
    if old_enemy.endswith(HALLOWEEN_TOWN_VERSION):
        return new_enemy + HALLOWEEN_TOWN_VERSION not in ENEMIES
    return not new_enemy.endswith(HALLOWEEN_TOWN_VERSION)


def can_replace(old_enemy, new_enemy):
    restrictions = ENEMIES[old_enemy].restrictions
    if ENEMIES[new_enemy].model == ENEMIES[old_enemy].model:
        return False
    if "only fliers" in restrictions and not ENEMIES[new_enemy].flies:
        return False
    if "not " + new_enemy in restrictions:
        return False
    return has_right_version(old_enemy, new_enemy)


def can_replace_in_room(old_enemy, new_enemy, room_name):
    restrictions = ENEMIES[old_enemy].restrictions
    if "not " + new_enemy + " in " + room_name in restrictions:
        return False
    return can_replace(old_enemy, new_enemy)


def draw_heartless(random):
    drawn_heartless = {}
    for old_enemy, enemy in ENEMIES.items():
        if enemy.is_boss:
            continue
        for room_name in enemy.places:
            choices = [name for name in HEARTLESS if can_replace_in_room(old_enemy, name, room_name)]
            enemies_in_room = drawn_heartless.setdefault(room_name, {})
            enemies_in_room[old_enemy] = random.choice(choices)
    return dict(sorted(drawn_heartless.items()))


def list_boss_fights():
    fights = []
    for name, enemy in ENEMIES.items():
        if enemy.is_boss:
            for place in enemy.places:
                fights.append((name, place))
    return fights


def are_bosses_allowed(fights, new_bosses):
    for fight, new_boss in zip(fights, new_bosses):
        old_boss = fight[0]
        if not can_replace(old_boss, new_boss):
            return False
    return True


def draw_bosses(random):
    fights = list_boss_fights()
    new_bosses = random.sample(BOSSES, len(fights))
    while not are_bosses_allowed(fights, new_bosses):
        new_bosses = random.sample(BOSSES, len(fights))
    drawn_bosses = {}
    for fight, new_boss in zip(fights, new_bosses):
        place = fight[1]
        drawn_bosses[place] = new_boss
    return drawn_bosses


def get_enemy_swaps(drawn_heartless):
    enemy_swaps = {}
    for room_name, enemies_in_room in drawn_heartless.items():
        swaps_in_room = {}
        for old_enemy, new_enemy in enemies_in_room.items():
            swap = {
                "model": ENEMIES[new_enemy].model,
                "motions": ENEMIES[new_enemy].motions,
            }
            swaps_in_room[ENEMIES[old_enemy].model] = swap
            swaps_in_room[ENEMIES[old_enemy].motions] = swap
        world_number = WORLD_NUMBERS[room_name[:2]]
        area_number = int(room_name[2:]) - 1
        swaps_in_world = enemy_swaps.setdefault(str(world_number), {})
        swaps_in_world[str(area_number)] = swaps_in_room
    return enemy_swaps


def get_replacement_name(boss):
    model = ENEMIES[boss].model
    version = ENEMIES[boss].version
    if version == "":
        return model
    return model + "_" + version


def get_boss_swaps(drawn_bosses):
    boss_swaps = {}
    for place, new_boss in drawn_bosses.items():
        for place_name in place.split("+"):
            boss_swaps[place_name] = get_replacement_name(new_boss)
    return boss_swaps


def get_fight_name(place):
    first_place = place.split("+")[0]
    return first_place.replace("_", " ").title()

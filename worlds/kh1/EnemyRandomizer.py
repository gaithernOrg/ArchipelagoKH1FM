from .Data import ENEMIES, ROOMS

HALLOWEEN_TOWN_VERSION = " (Halloween Town)"

ENEMIES_THAT_STAY_HOME = ["Battleship", "Oogie's Manor", "Phantom"]
BOSSES_THAT_KEEP_THEIR_FIGHT = ["Phantom"]

REPLACEMENTS = [name for name in ENEMIES if name not in ENEMIES_THAT_STAY_HOME]
HEARTLESS = [name for name in REPLACEMENTS if not ENEMIES[name].is_boss]
BOSSES = [name for name in REPLACEMENTS if ENEMIES[name].is_boss]


def has_right_version(old_enemy, new_enemy):
    if old_enemy.endswith(HALLOWEEN_TOWN_VERSION):
        return new_enemy + HALLOWEEN_TOWN_VERSION not in ENEMIES
    return not new_enemy.endswith(HALLOWEEN_TOWN_VERSION)


def can_replace(old_enemy, new_enemy, room):
    if new_enemy in room.exclude:
        return False
    if ENEMIES[new_enemy].model == ENEMIES[old_enemy].model:
        return False
    if ENEMIES[old_enemy].flies and not ENEMIES[new_enemy].flies:
        return False
    return has_right_version(old_enemy, new_enemy)


def draw_heartless(random):
    drawn_heartless = {}
    for room_name, room in ROOMS.items():
        enemies_in_room = {}
        for old_enemy in room.enemies:
            choices = [name for name in HEARTLESS if can_replace(old_enemy, name, room)]
            enemies_in_room[old_enemy] = random.choice(choices)
        if enemies_in_room:
            drawn_heartless[room_name] = enemies_in_room
    return drawn_heartless


def find_rooms_of_bosses(requires_flight):
    rooms_of_bosses = {}
    for room in ROOMS.values():
        for boss in room.bosses:
            if boss in BOSSES_THAT_KEEP_THEIR_FIGHT:
                continue
            if ENEMIES[boss].requires_flight == requires_flight:
                rooms_of_bosses[boss] = room
    return rooms_of_bosses


def are_bosses_allowed(drawn_bosses, rooms_of_bosses):
    for old_boss, new_boss in drawn_bosses.items():
        if not can_replace(old_boss, new_boss, rooms_of_bosses[old_boss]):
            return False
    return True


def shuffle_bosses(random, old_bosses, new_bosses):
    shuffled_bosses = random.sample(new_bosses, len(old_bosses))
    return dict(zip(old_bosses, shuffled_bosses))


def draw_group_of_bosses(random, requires_flight):
    rooms_of_bosses = find_rooms_of_bosses(requires_flight)
    old_bosses = list(rooms_of_bosses)
    new_bosses = [name for name in BOSSES if ENEMIES[name].requires_flight == requires_flight]
    drawn_bosses = shuffle_bosses(random, old_bosses, new_bosses)
    while not are_bosses_allowed(drawn_bosses, rooms_of_bosses):
        drawn_bosses = shuffle_bosses(random, old_bosses, new_bosses)
    return drawn_bosses


def draw_bosses(random):
    drawn_bosses = draw_group_of_bosses(random, requires_flight=False)
    drawn_bosses.update(draw_group_of_bosses(random, requires_flight=True))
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
        room = ROOMS[room_name]
        swaps_in_world = enemy_swaps.setdefault(str(room.world_number), {})
        swaps_in_world[str(room.area_number)] = swaps_in_room
    return enemy_swaps


def get_replacement_name(boss):
    model = ENEMIES[boss].model
    version = ENEMIES[boss].version
    if version == "":
        return model
    return model + "_" + version


def get_boss_swaps(drawn_bosses):
    boss_swaps = {}
    for old_boss, new_boss in drawn_bosses.items():
        boss_swaps[old_boss] = get_replacement_name(new_boss)
    return boss_swaps

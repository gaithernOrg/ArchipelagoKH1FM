import random

from .Locations import location_table

WORLD_IDS = {
    "Destiny Islands": "1",
    "Traverse Town": "3",
    "Wonderland": "4",
    "Deep Jungle": "5",
    "Agrabah": "8",
    "Atlantica": "9",
    "Halloween Town": "10",
    "Olympus Coliseum": "11",
    "Monstro": "12",
    "Neverland": "13",
    "Hollow Bastion": "15",
    "End of the World": "16",
}

CUP_IDS = {
    "Phil Cup": "phil_cup",
    "Pegasus Cup": "pegasus_cup",
    "Hercules Cup": "hercules_cup",
    "Hades Cup": "hades_cup",
}

SUPER_BOSS_IDS = {
    "Kurt Zisa": "kurt_zisa",
    "Phantom": "phantom",
    "Ice Titan": "ice_titan",
    "Sephiroth": "sephiroth",
    "Unknown": "unknown",
}

PLACE_IDS = {**WORLD_IDS, **CUP_IDS, **SUPER_BOSS_IDS}

NORMAL_LEVELS = {
    "Destiny Islands": 2,
    "Traverse Town": 3,
    "Wonderland": 4,
    "Olympus Coliseum": 5,
    "Deep Jungle": 6,
    "Phil Cup": 8,
    "Agrabah": 9,
    "Monstro": 10,
    "Pegasus Cup": 11,
    "Atlantica": 12,
    "Halloween Town": 13,
    "Neverland": 14,
    "Hercules Cup": 15,
    "Hollow Bastion": 16,
    "End of the World": 18,
    "Hades Cup": 19,
    "Kurt Zisa": 19,
    "Phantom": 19,
    "Ice Titan": 20,
    "Sephiroth": 20,
    "Unknown": 20,
}

GROUPS_NOT_TIED_TO_A_PLACE = {"Synth", "Accessory", "Augment"}


def get_battle_levels(world, location_spheres):
    if not world.options.scale_enemies_to_world and not world.options.scale_bosses_to_world:
        return {}
    if not world.options.scale_worlds_to_spheres:
        return dict(NORMAL_LEVELS)
    tie_breaker = random.Random(f"{world.multiworld.seed} {world.player} battle levels")
    first_spheres = get_first_spheres(location_spheres)
    return shuffle_levels(first_spheres, tie_breaker)


def get_first_spheres(location_spheres):
    unreachable_sphere = max(location_spheres.values(), default=0) + 1
    first_spheres = {}
    for place_name in NORMAL_LEVELS:
        first_spheres[place_name] = unreachable_sphere
    for location_name, location_data in location_table.items():
        if location_data.code not in location_spheres:
            continue
        place_name = get_place_name(location_name, location_data)
        if place_name is None:
            continue
        sphere = location_spheres[location_data.code]
        if sphere == -1:
            sphere = unreachable_sphere
        first_spheres[place_name] = min(first_spheres[place_name], sphere)
    return first_spheres


def get_place_name(location_name, location_data):
    if not GROUPS_NOT_TIED_TO_A_PLACE.isdisjoint(location_data.groups):
        return None
    if "Super Bosses" in location_data.groups:
        return find_name_in_location(SUPER_BOSS_IDS, location_name)
    if "Cups" in location_data.groups:
        return find_name_in_location(CUP_IDS, location_name)
    if location_data.region in WORLD_IDS:
        return location_data.region
    return None


def find_name_in_location(place_names, location_name):
    for place_name in place_names:
        if place_name in location_name:
            return place_name
    return None


def shuffle_levels(first_spheres, tie_breaker):
    place_names = list(NORMAL_LEVELS)
    tie_breaker.shuffle(place_names)
    place_names.sort(key=lambda place_name: first_spheres[place_name])
    levels = sorted(NORMAL_LEVELS.values())
    battle_levels = {}
    for place_name, level in zip(place_names, levels):
        battle_levels[place_name] = level
    return battle_levels


def get_world_levels(battle_levels):
    world_levels = {}
    for place_name, level in battle_levels.items():
        world_levels[PLACE_IDS[place_name]] = {
            "name": place_name,
            "normal_level": NORMAL_LEVELS[place_name],
            "level": level,
        }
    return world_levels

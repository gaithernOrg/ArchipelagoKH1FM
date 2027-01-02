from typing import Dict, List, Set

from BaseClasses import Entrance, Region
from . import Data
from .Locations import KH1Location, KH1LocationData, event_location_table, location_table


REGION_EXITS: Dict[str, List[str]] = {
    "Menu":             ["Awakening", "Levels", "World Map"],
    "Awakening":        [],
    "Levels":           [],
    "Homecoming":       [],
    "Accessories":      [],
    "World Map":        ["Destiny Islands", "Traverse Town", "Wonderland", "Olympus Coliseum", "Deep Jungle",
                         "Agrabah", "Monstro", "Atlantica", "Halloween Town", "Neverland", "Hollow Bastion",
                         "End of the World", "Homecoming", "Accessories"],
}

EXIT_TARGETS: Dict[str, str] = {
    "Traverse Town": "Traverse Town 1st District",
    "Wonderland": "Wonderland Rabbit Hole",
    "Olympus Coliseum": "Olympus Coliseum Coliseum Gates",
    "Deep Jungle": "Deep Jungle Tree House",
    "Agrabah": "Agrabah Plaza",
    "Monstro": "Monstro Mouth",
    "Atlantica": "Atlantica Tranquil Grotto",
    "Halloween Town": "Halloween Town Guillotine Gate",
    "Neverland": "Neverland Hold (Start)",
    "Hollow Bastion": "Hollow Bastion Rising Falls",
    "End of the World": "End of the World Gate to the Dark",
    "Destiny Islands": "Destiny Islands Seashore",
}

OPTION_DRIVEN_LOCATION_GROUPS: Set[str] = {"Levels", "Accessory", "Augment"}


def get_active_locations(kh1world) -> Dict[str, KH1LocationData]:
    option_driven_names = set(kh1world.get_level_check_locations())
    option_driven_names.update(kh1world.get_starting_accessory_locations())
    option_driven_names.update(kh1world.get_accessory_locations())
    active = {name: data for name, data in location_table.items()
              if OPTION_DRIVEN_LOCATION_GROUPS.isdisjoint((data.region, *data.groups)) or name in option_driven_names}
    return active | event_location_table


def get_region_names() -> List[str]:
    names = list(REGION_EXITS)
    for row in Data.entrances:
        for name in (row["From Region"], row["To Region"]):
            if name not in names:
                names.append(name)
    return names


def create_regions(kh1world):
    player = kh1world.player
    regions = {name: Region(name, player, kh1world.multiworld) for name in get_region_names()}

    for name, data in get_active_locations(kh1world).items():
        region = regions[data.region]
        region.locations.append(KH1Location(player, name, data.code, region))

    for name, exits in REGION_EXITS.items():
        regions[name].exits += [Entrance(player, exit, regions[name]) for exit in exits]

    for row in Data.entrances:
        source = regions[row["From Region"]]
        source.exits.append(Entrance(player, row["Entrance Name"], source))

    kh1world.multiworld.regions += regions.values()


def connect_entrances(kh1world):
    for exits in REGION_EXITS.values():
        for exit in exits:
            target = EXIT_TARGETS.get(exit, exit)
            kh1world.get_entrance(exit).connect(kh1world.get_region(target))

    for row in Data.entrances:
        arrival = kh1world.get_region(row["To Region"])
        kh1world.get_entrance(row["Entrance Name"]).connect(arrival)

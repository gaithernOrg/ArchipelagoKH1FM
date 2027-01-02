from rule_builder.field_resolvers import FromOption
from rule_builder.rules import Has, HasAll, Rule

from worlds.generic.Rules import add_item_rule
from ..Locations import get_locations_by_group, original_boss_by_event, world_of_region
from ..Items import item_name_groups
from ..Options import Day2Materials
from . import agrabah, atlantica, deep_jungle, destiny_islands, end_of_the_world
from . import halloween_town, hollow_bastion, hundred_acre_wood, monstro
from . import neverland, olympus_coliseum, traverse_town, wonderland
from ..Data import CHEST_KEYBLADES
from .bosses import build_boss_rules
from ._helpers import EOTW_ACCESS, X_WORLDS_3, X_WORLDS_4, X_WORLDS_6
from ._helpers import X_WORLDS_8, has_final_rest_door_rule, has_x_worlds_rule
from ._option_filters import KEYBLADES_UNLOCK_CHESTS_OFF, RAFT_FINISH_ON


def add_location_rule(location_rules: dict[str, Rule], location_name: str, rule: Rule) -> None:
    if location_name in location_rules:
        rule = location_rules[location_name] & rule
    location_rules[location_name] = rule


def build_area_rules(kh1world) -> dict[str, Rule]:
    location_rules: dict[str, Rule] = {}
    location_rules.update(traverse_town.build_rules(kh1world))
    location_rules.update(wonderland.build_rules())
    location_rules.update(deep_jungle.build_rules())
    location_rules.update(agrabah.build_rules())
    location_rules.update(monstro.build_rules())
    location_rules.update(halloween_town.build_rules())
    location_rules.update(olympus_coliseum.build_rules())
    location_rules.update(neverland.build_rules())
    location_rules.update(hollow_bastion.build_rules())
    location_rules.update(end_of_the_world.build_rules())
    location_rules.update(hundred_acre_wood.build_rules())
    location_rules.update(atlantica.build_rules())
    location_rules.update(destiny_islands.build_rules())
    return location_rules


def build_level_rules(kh1world) -> dict[str, Rule]:
    level_locations = kh1world.get_level_check_locations()
    location_rules: dict[str, Rule] = {}
    for level in range(2, 101):
        worlds_required = min((level - 1) // 10 * 2, 8)
        location_name = f"Level {level:03}"
        if location_name in level_locations:
            location_rules[location_name] = has_x_worlds_rule(worlds_required)
    return location_rules


def build_accessory_rules(kh1world) -> dict[str, Rule]:
    return {accessory: Has(accessory.replace("Accessory ", "")) for accessory in kh1world.get_accessory_locations()}


def build_homecoming_rule() -> Rule:
    raft_route = Has("Destiny Islands") & Has("Raft Materials", count=FromOption(Day2Materials)) & RAFT_FINISH_ON
    final_rest_route = EOTW_ACCESS & has_final_rest_door_rule()
    return X_WORLDS_8 & (raft_route | final_rest_route)


def build_homecoming_event_rules() -> dict[str, Rule]:
    return {
        "Homecoming Defeated Darkside": Has("Homecoming Defeated Ansem I"),
        "Homecoming Defeated Ansem II": Has("Homecoming Defeated Darkside"),
        "Final Ansem": Has("Homecoming Defeated Ansem II"),
    }


def add_boss_rules(location_rules: dict[str, Rule], boss_by_event: dict[str, str]) -> None:
    boss_rules = build_boss_rules()
    for event_name, boss in boss_by_event.items():
        add_location_rule(location_rules, event_name, boss_rules[boss])


def add_chest_rules(location_rules: dict[str, Rule]) -> None:
    for location_name, location_data in get_locations_by_group("Chest").items():
        world = world_of_region(location_data.region)
        chest_keyblade = Has(CHEST_KEYBLADES[world]) | KEYBLADES_UNLOCK_CHESTS_OFF
        add_location_rule(location_rules, location_name, chest_keyblade)


def add_regular_items_only_rules(kh1world, location_group: str) -> None:
    if kh1world.options.remote_items.current_key != "off":
        return
    player = kh1world.player
    for location_name in get_locations_by_group(location_group):
        add_item_rule(kh1world.get_location(location_name),
                      lambda item: item.player != player or item.name in item_name_groups["Items"])


def build_entrance_rules() -> dict[str, Rule]:
    return {
        "Destiny Islands": Has("Destiny Islands"),
        "Wonderland": Has("Wonderland") & X_WORLDS_3,
        "Olympus Coliseum": Has("Olympus Coliseum") & X_WORLDS_3,
        "Deep Jungle": Has("Deep Jungle") & X_WORLDS_3,
        "Agrabah": Has("Agrabah") & X_WORLDS_3,
        "Monstro": Has("Monstro") & X_WORLDS_3,
        "Atlantica": Has("Atlantica") & X_WORLDS_3,
        "Halloween Town": Has("Halloween Town") & X_WORLDS_3,
        "Neverland": Has("Neverland") & X_WORLDS_4,
        "Hollow Bastion": Has("Hollow Bastion") & X_WORLDS_6,
        "End of the World": X_WORLDS_8 & EOTW_ACCESS,
        "Homecoming": build_homecoming_rule(),
        "Traverse Town Magician's Study 100 Acre Wood Entrance": HasAll("Progressive Fire", "Old Book"),
    }


def add_room_rules(kh1world, location_rules: dict[str, Rule], entrance_rules: dict[str, Rule]) -> None:
    room_rules = traverse_town.build_room_rules()
    room_rules.update(wonderland.build_room_rules())
    for room_name, room_rule in room_rules.items():
        room = kh1world.get_region(room_name)
        for location in room.locations:
            add_location_rule(location_rules, location.name, room_rule)
        for exit in room.exits:
            add_location_rule(entrance_rules, exit.name, room_rule)


def build_rule_dicts(kh1world) -> tuple[dict[str, Rule], dict[str, Rule]]:
    location_rules = build_area_rules(kh1world)
    location_rules.update(build_level_rules(kh1world))
    location_rules.update(build_accessory_rules(kh1world))
    location_rules.update(build_homecoming_event_rules())
    location_rules.update(traverse_town.build_event_rules())
    location_rules.update(wonderland.build_event_rules())
    location_rules.update(olympus_coliseum.build_event_rules())
    location_rules.update(deep_jungle.build_event_rules())
    location_rules.update(agrabah.build_event_rules())
    location_rules.update(atlantica.build_event_rules())
    location_rules.update(halloween_town.build_event_rules())
    location_rules.update(neverland.build_event_rules())
    location_rules.update(hollow_bastion.build_event_rules())
    location_rules.update(destiny_islands.build_event_rules())
    add_boss_rules(location_rules, original_boss_by_event)
    add_chest_rules(location_rules)
    entrance_rules = build_entrance_rules()
    entrance_rules.update(traverse_town.build_door_rules())
    entrance_rules.update(wonderland.build_door_rules())
    entrance_rules.update(olympus_coliseum.build_door_rules())
    entrance_rules.update(deep_jungle.build_door_rules())
    entrance_rules.update(agrabah.build_door_rules())
    entrance_rules.update(monstro.build_door_rules())
    entrance_rules.update(atlantica.build_door_rules())
    entrance_rules.update(halloween_town.build_door_rules())
    entrance_rules.update(neverland.build_door_rules())
    entrance_rules.update(hollow_bastion.build_door_rules())
    entrance_rules.update(end_of_the_world.build_door_rules())
    entrance_rules.update(hundred_acre_wood.build_door_rules())
    entrance_rules.update(destiny_islands.build_door_rules())
    add_room_rules(kh1world, location_rules, entrance_rules)
    return location_rules, entrance_rules


def set_rules(kh1world) -> None:
    location_rules, entrance_rules = build_rule_dicts(kh1world)

    for name, rule in entrance_rules.items():
        kh1world.set_rule(kh1world.get_entrance(name), rule)
    for name, rule in location_rules.items():
        kh1world.set_rule(kh1world.get_location(name), rule)
    add_regular_items_only_rules(kh1world, "Synth")
    add_regular_items_only_rules(kh1world, "Rare Heartless")

    kh1world.multiworld.completion_condition[kh1world.player] = lambda state: state.has("Final Ansem", kh1world.player)

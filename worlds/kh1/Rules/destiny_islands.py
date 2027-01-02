from rule_builder.field_resolvers import FromOption
from rule_builder.rules import Has, Rule

from ..Options import Day1Materials, Day2Materials


def build_door_rules() -> dict[str, Rule]:
    day_1_finished = Has("Destiny Islands Seashore Day 1 Finished")

    return {
        "Destiny Islands Seashore Low Cove Entrance": day_1_finished,
        "Destiny Islands Seashore High Cove Entrance": day_1_finished,
        "Destiny Islands Seashore Secret Place Entrance": day_1_finished,
    }


def build_event_rules() -> dict[str, Rule]:
    day_1_materials_rule = Has("Raft Materials", count=FromOption(Day1Materials))
    day_2_materials_rule = Has("Raft Materials", count=FromOption(Day2Materials))

    return {
        "Destiny Islands Seashore Day 1 Finished": day_1_materials_rule,
        "Destiny Islands Cove Day 2 Finished": day_2_materials_rule,
    }


def build_rules() -> dict[str, Rule]:
    day_1_finished = Has("Destiny Islands Seashore Day 1 Finished")
    day_2_finished = Has("Destiny Islands Cove Day 2 Finished")
    defeated_selphie = Has("Destiny Islands Seashore Defeated Selphie")
    defeated_tidus = Has("Destiny Islands Seashore Defeated Tidus")
    defeated_wakka = Has("Destiny Islands Seashore Defeated Wakka")
    defeated_riku = Has("Destiny Islands Seashore Defeated Riku")

    return {
        "Destiny Islands Seashore Capture Fish 1 (Day 2)": day_1_finished,
        "Destiny Islands Seashore Capture Fish 2 (Day 2)": day_1_finished,
        "Destiny Islands Seashore Capture Fish 3 (Day 2)": day_1_finished,
        "Destiny Islands Seashore Gather Seagull Egg (Day 2)": day_1_finished,
        "Destiny Islands Gather Drinking Water (Day 2)": day_1_finished & Has("Empty Bottle"),
        "Destiny Islands Gather Coconut (Day 2)": day_1_finished,
        "Destiny Islands Seashore Talk to Kairi Potion Reward (Day 1)": day_1_finished,
        "Destiny Islands Seashore Talk to Kairi Hi-Potion Reward (Day 1)": day_1_finished,
        "Destiny Islands Cove Talk to Kairi Potion Reward (Day 2)": day_2_finished,
        "Destiny Islands Cove Talk to Kairi Hi-Potion Reward (Day 2)": day_2_finished,
        "Destiny Islands Seashore Defeat Riku (Day 1)": defeated_riku,
        "Destiny Islands Seashore Defeat Trio (Day 1)": defeated_selphie & defeated_tidus & defeated_wakka,
    }

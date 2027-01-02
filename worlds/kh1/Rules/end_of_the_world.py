from rule_builder.rules import Has, Rule

from ._helpers import BASIC_TOOLS, DODGE_ROLL_AND_AIR_GUARD, DUMBO_SKIP, DUMBO_SUMMON, GLIDE
from ._helpers import HIGH_JUMP, HIGH_JUMP_2, HIGH_JUMP_OR_GLIDE, by_difficulty


def build_door_rules() -> dict[str, Rule]:
    basic_tools_on_beginner = by_difficulty(beginner=BASIC_TOOLS, normal=True)
    defeated_chernabog = Has("End of the World Volcanic Crater Defeated Chernabog")
    heartless_defeated = Has("End of the World Linked Worlds Heartless Defeated")

    return {
        "End of the World Gate to the Dark Final Dimension Entrance": basic_tools_on_beginner,
        "End of the World Volcanic Crater Volcanic Crater (Depths) Entrance": defeated_chernabog,
        "End of the World Linked Worlds Final Rest Entrance": heartless_defeated,
    }


def build_rules() -> dict[str, Rule]:
    defeated_chernabog = Has("End of the World Volcanic Crater Defeated Chernabog")

    giant_crevasse_2nd_3rd = by_difficulty(beginner=HIGH_JUMP_OR_GLIDE, normal=True)

    giant_crevasse_4th_chest_rule = by_difficulty(
        beginner=GLIDE,
        proud=HIGH_JUMP_2 | DUMBO_SUMMON,
        minimal=DODGE_ROLL_AND_AIR_GUARD,
    )
    world_terminus_agrabah_chest_rule = by_difficulty(
        beginner=HIGH_JUMP,
        proud=DUMBO_SKIP & Has("Summon Anywhere"),
    )

    return {
        "End of the World Giant Crevasse 5th Chest": by_difficulty(beginner=GLIDE, proud=True),
        "End of the World Giant Crevasse 1st Chest": by_difficulty(beginner=HIGH_JUMP | GLIDE, proud=True),
        "End of the World Giant Crevasse 2nd Chest": giant_crevasse_2nd_3rd,
        "End of the World Giant Crevasse 3rd Chest": giant_crevasse_2nd_3rd,
        "End of the World Giant Crevasse 4th Chest": giant_crevasse_4th_chest_rule,
        "End of the World World Terminus Agrabah Chest": world_terminus_agrabah_chest_rule,
        "End of the World Linked Worlds White Mushroom Thunder x3 Reward": Has("Progressive Thunder"),
        "End of the World Defeat Chernabog Superglide Event": defeated_chernabog,
    }

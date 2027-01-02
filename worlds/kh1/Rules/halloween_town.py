from rule_builder.rules import Has, HasAny, Rule

from ._helpers import BASIC_TOOLS, COMBO_MASTER, DODGE_ROLL_AND_AIR_GUARD, DUMBO_SKIP, GLIDE
from ._helpers import HIGH_JUMP, HIGH_JUMP_2, HIGH_JUMP_3, HIGH_JUMP_AND_GLIDE
from ._helpers import HIGH_JUMP_OR_GLIDE, by_difficulty, has_key_item_rule, has_oogie_manor_rule


def build_door_rules() -> dict[str, Rule]:
    forget_me_not_delivered = Has("Halloween Town Research Lab Forget-Me-Not Delivered")
    heart_stolen = Has("Halloween Town Graveyard Heart Stolen")
    lever_pulled = Has("Halloween Town Evil Playroom Lever Pulled")
    defeated_oogie_boogie = Has("Halloween Town Torture Chamber Defeated Oogie Boogie")
    defeated_oogies_manor = Has("Halloween Town Manor Ruins Defeated Oogie's Manor")
    oogie_manor = has_oogie_manor_rule()

    return {
        "Halloween Town Graveyard Boneyard Entrance": forget_me_not_delivered,
        "Halloween Town Graveyard Moonlight Hill Entrance": forget_me_not_delivered,
        "Halloween Town Moonlight Hill Bridge Entrance": heart_stolen,
        "Halloween Town Moonlight Hill Cemetery Entrance": defeated_oogies_manor,
        "Halloween Town Oogie's Manor Evil Playroom Entrance": oogie_manor,
        "Halloween Town Oogie's Manor Torture Chamber Entrance": lever_pulled,
        "Halloween Town Bridge Manor Ruins Entrance": defeated_oogie_boogie,
    }


def build_event_rules() -> dict[str, Rule]:
    met_jack = Has("Halloween Town Guillotine Square Met Jack")
    heart_experiment_seen = Has("Halloween Town Research Lab Heart Experiment Seen")
    heartless_out_of_control = Has("Halloween Town Lab Entryway Heartless Out of Control")
    sally_met = Has("Halloween Town Graveyard Sally Met")
    forget_me_not_delivered = Has("Halloween Town Research Lab Forget-Me-Not Delivered")
    pumpkin_smashed = Has("Halloween Town Boneyard Pumpkin Smashed")
    jack_in_the_box_delivered = Has("Halloween Town Research Lab Jack-In-The-Box Delivered")
    defeated_lock_shock_and_barrel = Has("Halloween Town Evil Playroom Defeated Lock Shock and Barrel")
    forget_me_not = has_key_item_rule("Forget-Me-Not")
    jack_in_the_box = has_key_item_rule("Jack-In-The-Box")

    return {
        "Halloween Town Research Lab Heart Experiment Seen": met_jack,
        "Halloween Town Lab Entryway Heartless Out of Control": heart_experiment_seen,
        "Halloween Town Graveyard Sally Met": heartless_out_of_control,
        "Halloween Town Research Lab Forget-Me-Not Delivered": sally_met & forget_me_not,
        "Halloween Town Boneyard Pumpkin Smashed": forget_me_not_delivered,
        "Halloween Town Research Lab Jack-In-The-Box Delivered": pumpkin_smashed & jack_in_the_box,
        "Halloween Town Graveyard Heart Stolen": jack_in_the_box_delivered,
        "Halloween Town Evil Playroom Lever Pulled": defeated_lock_shock_and_barrel,
    }


def build_rules() -> dict[str, Rule]:
    defeated_oogie_boogie = Has("Halloween Town Torture Chamber Defeated Oogie Boogie")
    defeated_oogies_manor = Has("Halloween Town Manor Ruins Defeated Oogie's Manor")
    oogie_manor = has_oogie_manor_rule()

    pumpkin_structure = (
        by_difficulty(beginner=HIGH_JUMP, normal=GLIDE, proud=DUMBO_SKIP)
        & by_difficulty(beginner=GLIDE, normal=HIGH_JUMP_2, proud=COMBO_MASTER | DODGE_ROLL_AND_AIR_GUARD)
    )

    bridge_right_of_gate_chest_rule = by_difficulty(
        beginner=GLIDE | HIGH_JUMP_3,
        normal=HIGH_JUMP_2,
        proud=HIGH_JUMP,
        minimal=True,
    )
    lower_iron_cage_chest_rule = oogie_manor & by_difficulty(
        beginner=BASIC_TOOLS | GLIDE,
        normal=True,
    )
    upper_iron_cage_chest_rule = oogie_manor & by_difficulty(
        beginner=BASIC_TOOLS | HIGH_JUMP_AND_GLIDE,
        normal=True,
    )
    guillotine_square_high_tower_chest_rule = by_difficulty(
        beginner=HIGH_JUMP_AND_GLIDE,
        normal=HIGH_JUMP_OR_GLIDE,
        proud=DUMBO_SKIP,
    )
    bridge_left_of_gate_chest_rule = by_difficulty(
        beginner=GLIDE | HIGH_JUMP,
        proud=True,
    )

    return {
        "Halloween Town Moonlight Hill White Trinity Chest": Has("White Trinity"),
        "Halloween Town Oogie's Manor Hollow Chest": defeated_oogie_boogie,
        "Halloween Town Oogie's Manor Grounds Red Trinity Chest": Has("Red Trinity"),
        "Halloween Town Defeat Oogie Boogie Holy Circlet Event": defeated_oogie_boogie,
        "Halloween Town Defeat Oogie's Manor Gravity Event": defeated_oogies_manor,
        "Halloween Town Seal Keyhole Pumpkinhead Event": defeated_oogies_manor,
        "Halloween Town Defeat Oogie Boogie Ansem's Report 7": defeated_oogie_boogie,
        "Halloween Town Bridge Right of Gate Chest": bridge_right_of_gate_chest_rule,
        "Halloween Town Oogie's Manor Lower Iron Cage Chest": lower_iron_cage_chest_rule,
        "Halloween Town Oogie's Manor Upper Iron Cage Chest": upper_iron_cage_chest_rule,
        "Halloween Town Guillotine Square High Tower Chest": guillotine_square_high_tower_chest_rule,
        "Halloween Town Guillotine Square Pumpkin Structure Left Chest": pumpkin_structure,
        "Halloween Town Guillotine Square Pumpkin Structure Right Chest": pumpkin_structure,
        "Halloween Town Bridge Left of Gate Chest": bridge_left_of_gate_chest_rule,
        "Halloween Town Graveyard White Mushroom Aero x3 Reward": defeated_oogies_manor & Has("Progressive Aero"),
        "Halloween Town Bridge Rare Truffle Juggle 100 Reward": defeated_oogies_manor & Has("Progressive Aero", count=2),
        "Halloween Town Manor Ruins Chimera 9 Heads Reward": defeated_oogies_manor & Has("Progressive Aero", count=3) & HasAny("Genie", "Bambi", "Simba"),
    }

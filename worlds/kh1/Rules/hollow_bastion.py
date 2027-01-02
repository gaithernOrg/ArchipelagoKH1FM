from rule_builder.rules import Has, HasAll, Rule

from ._helpers import COMBO_MASTER, DODGE_ROLL_AND_AIR_GUARD, DUMBO_SKIP
from ._helpers import DUMBO_SUMMON, EMBLEMS, GLIDE, HIGH_JUMP
from ._helpers import HIGH_JUMP_2, HIGH_JUMP_3, HIGH_JUMP_AND_GLIDE
from ._helpers import X_WORLDS_8, by_difficulty, has_key_item_rule


def build_door_rules() -> dict[str, Rule]:
    castle_gates_opened = Has("Hollow Bastion Waterway Castle Gates Opened")
    defeated_riku = Has("Hollow Bastion Entrance Hall Defeated Riku")
    emblem_door_opened = Has("Hollow Bastion Entrance Hall Emblem Door Opened")
    defeated_maleficent = Has("Hollow Bastion Castle Chapel Defeated Maleficent")
    beast_joined = Has("Hollow Bastion Rising Falls Beast Joined")
    emblems_or_high_jump_and_glide = by_difficulty(
        beginner=EMBLEMS,
        normal=HIGH_JUMP_3 & GLIDE,
        proud=(HIGH_JUMP_2 | DUMBO_SKIP) & GLIDE,
        minimal=HIGH_JUMP_AND_GLIDE,
    )
    castle_gates_lift_stop = defeated_riku & emblems_or_high_jump_and_glide

    return {
        "Hollow Bastion Castle Gates Entrance Hall Entrance": castle_gates_opened,
        "Hollow Bastion Entrance Hall Low Library Entrance": defeated_riku,
        "Hollow Bastion Entrance Hall High Library Entrance": defeated_riku,
        "Hollow Bastion Entrance Hall Lift Stop (Emblem Door) Entrance": emblem_door_opened,
        "Hollow Bastion Lift Stop (Library) Lift Stop (Emblem Door) Entrance": emblem_door_opened,
        "Hollow Bastion Castle Gates Great Crest Entrance": emblem_door_opened,
        "Hollow Bastion Castle Gates Lift Stop (Castle Gates) Entrance": castle_gates_lift_stop,
        "Hollow Bastion Waterway Low Lift Stop (Castle Gates) Entrance": castle_gates_lift_stop,
        "Hollow Bastion Waterway High Lift Stop (Castle Gates) Entrance": castle_gates_lift_stop,
        "Hollow Bastion Castle Chapel Castle Chapel (Portal) Entrance": defeated_maleficent,
        "Hollow Bastion Grand Hall Dark Depths Entrance": beast_joined,
    }


def build_event_rules() -> dict[str, Rule]:
    defeated_riku = Has("Hollow Bastion Entrance Hall Defeated Riku")
    defeated_dragon_maleficent = Has("Hollow Bastion Castle Chapel (Portal) Defeated Dragon Maleficent")
    defeated_ansem_riku = Has("Hollow Bastion Grand Hall Defeated Ansem-Riku")
    escaped = Has("Hollow Bastion Entrance Hall Escaped")
    defeated_behemoth = Has("Hollow Bastion Dark Depths Defeated Behemoth")
    keyhole_sealed = Has("Hollow Bastion Dark Depths Keyhole Sealed")

    return {
        "Hollow Bastion Entrance Hall Emblem Door Opened": defeated_riku & EMBLEMS,
        "Hollow Bastion Grand Hall Defeated Ansem-Riku": defeated_dragon_maleficent,
        "Hollow Bastion Entrance Hall Escaped": defeated_ansem_riku,
        "Hollow Bastion Rising Falls Beast Joined": escaped,
        "Hollow Bastion Dark Depths Keyhole Sealed": defeated_behemoth,
        "Hollow Bastion Castle Chapel (Portal) Defeated Unknown": keyhole_sealed & X_WORLDS_8,
    }


def build_rules() -> dict[str, Rule]:
    defeated_riku = Has("Hollow Bastion Entrance Hall Defeated Riku")
    emblem_door_opened = Has("Hollow Bastion Entrance Hall Emblem Door Opened")
    switch_pressed = Has("Hollow Bastion High Tower Switch Pressed")
    defeated_maleficent = Has("Hollow Bastion Castle Chapel Defeated Maleficent")
    defeated_dragon_maleficent = Has("Hollow Bastion Castle Chapel (Portal) Defeated Dragon Maleficent")
    defeated_ansem_riku = Has("Hollow Bastion Grand Hall Defeated Ansem-Riku")
    defeated_behemoth = Has("Hollow Bastion Dark Depths Defeated Behemoth")
    beast_joined = Has("Hollow Bastion Rising Falls Beast Joined")
    keyhole_sealed = Has("Hollow Bastion Dark Depths Keyhole Sealed")
    defeated_unknown = Has("Hollow Bastion Castle Chapel (Portal) Defeated Unknown")
    theon_vol_6 = has_key_item_rule("Theon Vol. 6")

    emblems_or_high_jump_and_glide = by_difficulty(
        beginner=EMBLEMS,
        normal=HIGH_JUMP_3 & GLIDE,
        proud=(HIGH_JUMP_2 | DUMBO_SKIP) & GLIDE,
        minimal=HIGH_JUMP_AND_GLIDE,
    )
    emblems_or_high_jump = by_difficulty(
        beginner=EMBLEMS,
        normal=HIGH_JUMP_3,
        proud=HIGH_JUMP_2 | DUMBO_SKIP,
        minimal=HIGH_JUMP_AND_GLIDE,
    )
    emblem_piece_chest_fountain_rule = by_difficulty(
        beginner=theon_vol_6 | EMBLEMS,
        normal=HIGH_JUMP_3,
        proud=HIGH_JUMP_2,
    )
    floating_platform_near_save_chest_rule = by_difficulty(
        beginner=HIGH_JUMP | GLIDE | Has("Progressive Blizzard"),
        proud=DUMBO_SUMMON,
        minimal=DODGE_ROLL_AND_AIR_GUARD,
    )
    floating_platform_near_bubble_chest_rule = by_difficulty(
        beginner=HIGH_JUMP | GLIDE | Has("Progressive Blizzard"),
        proud=DUMBO_SUMMON,
        minimal=HasAll("Dodge Roll", "Air Guard/Dodge Roll", "Combo Master") & Has("Air Combo Plus", count=2),
    )
    rising_falls_high_platform_chest_rule = by_difficulty(
        beginner=GLIDE | (Has("Progressive Blizzard") & EMBLEMS),
        normal=HIGH_JUMP_3,
        proud=HIGH_JUMP | COMBO_MASTER | DODGE_ROLL_AND_AIR_GUARD | DUMBO_SUMMON,
        minimal=True,
    )
    base_level_platform_near_entrance_chest_rule = by_difficulty(
        beginner=GLIDE | HIGH_JUMP,
        normal=True,
    )
    sliding_blocks_chest_rule = Has("Progressive Gravity") & by_difficulty(beginner=GLIDE, normal=True)
    waterway_blizzard_on_bubble_chest_rule = by_difficulty(
        beginner=Has("Progressive Blizzard") & HIGH_JUMP,
        normal=HIGH_JUMP_3,
    )
    left_of_emblem_door_chest_rule = by_difficulty(
        beginner=HIGH_JUMP,
        proud=DUMBO_SKIP & (EMBLEMS | Has("Summon Anywhere")),
    )
    flame_emblem_piece_rule = (
        emblem_piece_chest_fountain_rule
        & by_difficulty(beginner=Has("Progressive Fire"), minimal=EMBLEMS)
        & by_difficulty(beginner=GLIDE | Has("Progressive Thunder"), normal=HIGH_JUMP, proud=True)
    )

    return {
        "Hollow Bastion Rising Falls Under Water 2nd Chest": emblem_door_opened,
        "Hollow Bastion High Tower 2nd Gravity Chest": Has("Progressive Gravity"),
        "Hollow Bastion High Tower 1st Gravity Chest": Has("Progressive Gravity"),
        "Hollow Bastion Lift Stop Library Node After High Tower Switch Gravity Chest": switch_pressed & Has("Progressive Gravity"),
        "Hollow Bastion Lift Stop Library Node Gravity Chest": Has("Progressive Gravity"),
        "Hollow Bastion Lift Stop Outside Library Gravity Chest": Has("Progressive Gravity"),
        "Hollow Bastion Rising Falls White Trinity Chest": defeated_riku & Has("White Trinity"),
        "Hollow Bastion Defeat Maleficent Donald Cheer Event": defeated_maleficent,
        "Hollow Bastion Defeat Dragon Maleficent Fireglow Event": defeated_dragon_maleficent,
        "Hollow Bastion Defeat Riku II Ragnarok Event": defeated_ansem_riku,
        "Hollow Bastion Defeat Behemoth Omega Arts Event": defeated_behemoth,
        "Hollow Bastion Speak to Princesses Fire Event": beast_joined,
        "Hollow Bastion Speak with Aerith Ansem's Report 2": keyhole_sealed,
        "Hollow Bastion Speak with Aerith Ansem's Report 4": keyhole_sealed,
        "Hollow Bastion Defeat Maleficent Ansem's Report 5": defeated_maleficent,
        "Hollow Bastion Speak with Aerith Ansem's Report 6": keyhole_sealed,
        "Hollow Bastion Speak with Aerith Ansem's Report 10": keyhole_sealed,
        "Hollow Bastion Library Speak to Belle Divine Rose": beast_joined,
        "Hollow Bastion Library Speak to Aerith Cure": keyhole_sealed,
        "Hollow Bastion Great Crest Blue Trinity": Has("Blue Trinity"),
        "Hollow Bastion Dungeon Blue Trinity": defeated_riku & Has("Blue Trinity"),
        "Hollow Bastion Rising Falls Floating Platform Near Save Chest": floating_platform_near_save_chest_rule,
        "Hollow Bastion Rising Falls Floating Platform Near Bubble Chest": floating_platform_near_bubble_chest_rule,
        "Hollow Bastion Rising Falls High Platform Chest": rising_falls_high_platform_chest_rule,
        "Hollow Bastion Castle Gates Gravity Chest": Has("Progressive Gravity") & emblems_or_high_jump_and_glide,
        "Hollow Bastion Lift Stop Heartless Sigil Door Gravity Chest": Has("Progressive Gravity"),
        "Hollow Bastion Castle Gates Freestanding Pillar Chest": emblems_or_high_jump,
        "Hollow Bastion Castle Gates High Pillar Chest": emblems_or_high_jump,
        "Hollow Bastion Base Level Platform Near Entrance Chest": base_level_platform_near_entrance_chest_rule,
        "Hollow Bastion Lift Stop Under High Tower Sliding Blocks Chest": sliding_blocks_chest_rule,
        "Hollow Bastion Waterway Blizzard on Bubble Chest": waterway_blizzard_on_bubble_chest_rule,
        "Hollow Bastion Entrance Hall Left of Emblem Door Chest": defeated_riku & left_of_emblem_door_chest_rule,
        "Hollow Bastion Entrance Hall Emblem Piece (Flame)": defeated_riku & flame_emblem_piece_rule,
        "Hollow Bastion Entrance Hall Emblem Piece (Chest)": defeated_riku & emblem_piece_chest_fountain_rule,
        "Hollow Bastion Entrance Hall Emblem Piece (Statue)": defeated_riku & emblem_piece_chest_fountain_rule & Has("Red Trinity"),
        "Hollow Bastion Entrance Hall Emblem Piece (Fountain)": defeated_riku & emblem_piece_chest_fountain_rule,
        "Hollow Bastion Defeat Unknown Ansem's Report 13": defeated_unknown,
        "Hollow Bastion Defeat Unknown EXP Necklace Event": defeated_unknown,
        "Hollow Bastion Grand Hall Stealth Soldier Defeat Reward": keyhole_sealed & Has("Progressive Stop"),
        "Hollow Bastion Defeat Riku I White Trinity Event": defeated_riku,
    }

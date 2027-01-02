from rule_builder.rules import Has, HasAll, Rule

from ._helpers import COMBO_MASTER, DODGE_ROLL_AND_AIR_GUARD, DUMBO_SKIP
from ._helpers import DUMBO_SUMMON, GLIDE
from ._helpers import HIGH_JUMP, HIGH_JUMP_2, HIGH_JUMP_3
from ._helpers import HIGH_JUMP_AND_GLIDE, HIGH_JUMP_OR_GLIDE, X_WORLDS_8, by_difficulty


def build_door_rules() -> dict[str, Rule]:
    gate_opened_from_house = Has("Agrabah Aladdin's House Gate Opened")
    gate_opened_from_alley = Has("Agrabah Alley Gate Opened")
    met_jasmine = Has("Agrabah Alley Met Jasmine")
    carpet_freed = Has("Agrabah Aladdin's House Carpet Freed")
    defeated_pot_centipede = Has("Agrabah Main Street Defeated Pot Centipede")
    defeated_guardian = Has("Agrabah Desert Cave Defeated Cave of Wonders Guardian")
    pillar_destroyed = Has("Agrabah Cave of Wonders Hidden Room Pillar Destroyed")
    defeated_jafar = Has("Agrabah Cave of Wonders Lamp Chamber Defeated Jafar")
    defeated_genie_jafar = Has("Agrabah Cave of Wonders Core Defeated Genie Jafar")

    return {
        "Agrabah Plaza High Main Street Entrance": gate_opened_from_house,
        "Agrabah Main Street High Plaza Entrance": gate_opened_from_house,
        "Agrabah Alley High Main Street Entrance": gate_opened_from_alley,
        "Agrabah Main Street High Alley Entrance": gate_opened_from_alley,
        "Agrabah Main Street Palace Gates Entrance": defeated_pot_centipede,
        "Agrabah Main Street High Palace Gates Entrance": defeated_pot_centipede,
        "Agrabah Desert Desert Cave Entrance": met_jasmine & carpet_freed,
        "Agrabah Desert Cave Entrance Entrance": defeated_guardian,
        "Agrabah Cave of Wonders Treasure Room Lamp Chamber Entrance": pillar_destroyed,
        "Agrabah Cave of Wonders Lamp Chamber Core Entrance": defeated_jafar,
        "Agrabah Cave of Wonders Lamp Chamber Escape Entrance": defeated_genie_jafar,
    }


def build_event_rules() -> dict[str, Rule]:
    all_gates_opened = HasAll(
        "Agrabah Aladdin's House Gate Opened",
        "Agrabah Alley Gate Opened",
        "Agrabah Bazaar Gate Opened",
    )
    aladdin_rescued = Has("Agrabah Desert Cave Aladdin Rescued")
    met_genie = Has("Agrabah Desert Met Genie")
    jasmine_missing = Has("Agrabah Aladdin's House Jasmine Missing")
    defeated_pot_centipede = Has("Agrabah Main Street Defeated Pot Centipede")
    escaped = Has("Agrabah Cave of Wonders Escape Escaped")
    keyhole_sealed = Has("Agrabah Aladdin's House Keyhole Sealed")

    return {
        "Agrabah Desert Met Genie": aladdin_rescued,
        "Agrabah Aladdin's House Jasmine Missing": met_genie,
        "Agrabah Main Street Defeated Pot Centipede": jasmine_missing & all_gates_opened,
        "Agrabah Desert Cave Defeated Cave of Wonders Guardian": defeated_pot_centipede,
        "Agrabah Aladdin's House Keyhole Sealed": escaped,
        "Agrabah Desert Defeated Kurt Zisa": keyhole_sealed & X_WORLDS_8,
    }


def build_rules() -> dict[str, Rule]:
    defeated_pot_centipede = Has("Agrabah Main Street Defeated Pot Centipede")
    defeated_jafar = Has("Agrabah Cave of Wonders Lamp Chamber Defeated Jafar")
    defeated_genie_jafar = Has("Agrabah Cave of Wonders Core Defeated Genie Jafar")
    keyhole_sealed = Has("Agrabah Aladdin's House Keyhole Sealed")
    defeated_kurt_zisa = Has("Agrabah Desert Defeated Kurt Zisa")

    hidden_room_rule = by_difficulty(beginner=Has("Yellow Trinity"), normal=HIGH_JUMP, proud=GLIDE)

    main_street_high_chest_rule = by_difficulty(
        beginner=HIGH_JUMP,
        normal=GLIDE,
        proud=DUMBO_SKIP,
    )
    palace_gates_opposite_chest_rule = by_difficulty(
        beginner=HIGH_JUMP,
        proud=GLIDE,
        minimal=True,
    )
    palace_gates_close_chest_rule = by_difficulty(
        beginner=HIGH_JUMP_AND_GLIDE,
        normal=HIGH_JUMP_3,
        proud=HIGH_JUMP_2 | GLIDE | HasAll("High Jump", "Combo Master"),
        minimal=COMBO_MASTER | DUMBO_SUMMON,
    )
    tall_tower_chest_rule = by_difficulty(
        beginner=GLIDE,
        normal=HIGH_JUMP_2,
        proud=COMBO_MASTER | DUMBO_SKIP | HIGH_JUMP | DODGE_ROLL_AND_AIR_GUARD,
        minimal=True,
    )
    bottomless_hall_pillar_chest_rule = by_difficulty(
        beginner=GLIDE,
        normal=HIGH_JUMP,
        proud=True,
    )

    rules: dict[str, Rule] = {
        "Agrabah Storage Green Trinity Chest": Has("Green Trinity"),
        "Agrabah Cave of Wonders Silent Chamber Blue Trinity Chest": Has("Blue Trinity"),
        "Agrabah Cave of Wonders Entrance White Trinity Chest": Has("White Trinity"),
        "Agrabah Bazaar Blue Trinity": Has("Blue Trinity"),
        "Agrabah Cave of Wonders Treasure Room Red Trinity": Has("Red Trinity"),
        "Agrabah Main Street High Above Palace Gates Entrance Chest": main_street_high_chest_rule,
        "Agrabah Palace Gates High Opposite Palace Chest": palace_gates_opposite_chest_rule,
        "Agrabah Palace Gates High Close to Palace Chest": palace_gates_close_chest_rule,
        "Agrabah Cave of Wonders Entrance Tall Tower Chest": tall_tower_chest_rule,
        "Agrabah Cave of Wonders Bottomless Hall Pillar Chest": bottomless_hall_pillar_chest_rule,
        "Agrabah Cave of Wonders Hidden Room Right Chest": hidden_room_rule,
        "Agrabah Cave of Wonders Hidden Room Left Chest": hidden_room_rule,
        "Agrabah Cave of Wonders Dark Chamber Near Save Chest": by_difficulty(beginner=HIGH_JUMP_OR_GLIDE, normal=True),
        "Agrabah Defeat Kurt Zisa Ansem's Report 11": defeated_kurt_zisa,
        "Agrabah Defeat Kurt Zisa Zantetsuken Event": defeated_kurt_zisa,
        "Agrabah Defeat Pot Centipede Ray of Light Event": defeated_pot_centipede,
        "Agrabah Defeat Jafar Blizzard Event": defeated_jafar,
        "Agrabah Defeat Jafar Genie Fire Event": defeated_genie_jafar,
        "Agrabah Defeat Jafar Genie Ansem's Report 1": defeated_genie_jafar,
        "Agrabah Seal Keyhole Genie Event": keyhole_sealed,
        "Agrabah Seal Keyhole Three Wishes Event": keyhole_sealed,
        "Agrabah Seal Keyhole Green Trinity Event": keyhole_sealed,
        "Agrabah Bazaar Black Fungi Defeat Reward": defeated_genie_jafar,
        "Agrabah Cave of Wonders Treasure Room White Mushroom Gravity x3 Reward": defeated_genie_jafar & Has("Progressive Gravity"),
        "Agrabah Palace Gates Pot Scorpion Defeated Reward": defeated_genie_jafar & Has("Guard"),
    }

    return rules

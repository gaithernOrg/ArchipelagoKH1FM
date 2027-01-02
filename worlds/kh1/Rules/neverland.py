from rule_builder.rules import Has, Rule

from ._helpers import BASIC_TOOLS, GLIDE, HIGH_JUMP_3, by_difficulty


def build_door_rules() -> dict[str, Rule]:
    defeated_anti_sora = Has("Neverland Captain's Cabin Defeated Anti-Sora")
    wendy_found = Has("Neverland Cabin Wendy Found")
    defeated_captain_hook = Has("Neverland Pirate Ship Defeated Captain Hook")

    return {
        "Neverland Hold Hold (Yellow Trinity) Entrance": Has("Yellow Trinity"),
        "Neverland Cabin (Green Trinity) Captain's Cabin Entrance": Has("Green Trinity"),
        "Neverland Cabin (Upper Deck) Cabin Entrance": defeated_anti_sora,
        "Neverland Captain's Cabin Cabin Entrance": defeated_anti_sora,
        "Neverland Captain's Cabin Pirate Ship Entrance": wendy_found,
        "Neverland Cabin (Upper Deck) Pirate Ship Entrance": wendy_found,
        "Neverland Pirate Ship Clock Tower Entrance": defeated_captain_hook,
    }


def build_event_rules() -> dict[str, Rule]:
    learned_to_fly = Has("Neverland Pirate Ship Learned to Fly")
    keyhole_sealed = Has("Neverland Clock Tower Keyhole Sealed")

    return {
        "Neverland Pirate Ship Defeated Captain Hook": learned_to_fly,
        "Neverland Clock Tower Defeated Phantom": keyhole_sealed,
    }


def build_rules() -> dict[str, Rule]:
    defeated_anti_sora = Has("Neverland Captain's Cabin Defeated Anti-Sora")
    learned_to_fly = Has("Neverland Pirate Ship Learned to Fly")
    defeated_captain_hook = Has("Neverland Pirate Ship Defeated Captain Hook")
    keyhole_sealed = Has("Neverland Clock Tower Keyhole Sealed")
    defeated_phantom = Has("Neverland Clock Tower Defeated Phantom")
    hold_flight = by_difficulty(
        beginner=defeated_captain_hook | (GLIDE & BASIC_TOOLS),
        normal=GLIDE | HIGH_JUMP_3,
    )

    return {
        "Neverland Hold Flight 1st Chest": hold_flight,
        "Neverland Hold Flight 2nd Chest": hold_flight,
        "Neverland Captain's Cabin Chest": defeated_anti_sora,
        "Neverland Defeat Anti Sora Raven's Claw Event": defeated_anti_sora,
        "Neverland Pirate Ship Deck White Trinity Chest": Has("White Trinity"),
        "Neverland Pirate Ship Crows Nest Chest": learned_to_fly,
        "Neverland Encounter Hook Cure Event": learned_to_fly,
        "Neverland Defeat Captain Hook Ars Arcanum Event": defeated_captain_hook,
        "Neverland Defeat Hook Ansem's Report 9": defeated_captain_hook,
        "Neverland Seal Keyhole Fairy Harp Event": keyhole_sealed,
        "Neverland Seal Keyhole Tinker Bell Event": keyhole_sealed,
        "Neverland Seal Keyhole Glide Event": keyhole_sealed,
        "Neverland Seal Keyhole Navi-G Piece Event": keyhole_sealed,
        "Neverland Clock Tower 01:00 Door": keyhole_sealed,
        "Neverland Clock Tower 02:00 Door": keyhole_sealed,
        "Neverland Clock Tower 03:00 Door": keyhole_sealed,
        "Neverland Clock Tower 04:00 Door": keyhole_sealed,
        "Neverland Clock Tower 05:00 Door": keyhole_sealed,
        "Neverland Clock Tower 06:00 Door": keyhole_sealed,
        "Neverland Clock Tower 07:00 Door": keyhole_sealed,
        "Neverland Clock Tower 08:00 Door": keyhole_sealed,
        "Neverland Clock Tower 09:00 Door": keyhole_sealed,
        "Neverland Clock Tower 10:00 Door": keyhole_sealed,
        "Neverland Clock Tower 11:00 Door": keyhole_sealed,
        "Neverland Clock Tower 12:00 Door": keyhole_sealed,
        "Neverland Defeat Phantom Stop Event": defeated_phantom,
        "Neverland Pirate Ship Jet Balloon Defeat Reward": keyhole_sealed & Has("Progressive Stop") & Has("Progressive Aero", count=3),
    }

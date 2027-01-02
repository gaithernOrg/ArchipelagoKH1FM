from rule_builder.rules import Has, Rule

from ._helpers import has_key_item_rule


def build_door_rules() -> dict[str, Rule]:
    den_of_tides_opened = Has("Atlantica Sunken Ship Den of Tides Opened")
    defeated_ursula = Has("Atlantica Ursula's Lair Defeated Ursula")

    return {
        "Atlantica Sunken Ship Den of Tides Entrance": den_of_tides_opened,
        "Atlantica Calm Depths Triton's Throne Entrance": defeated_ursula & Has("Mermaid Kick"),
    }


def build_event_rules() -> dict[str, Rule]:
    met_triton = Has("Atlantica Triton's Throne Met Triton")
    ariel_joined = Has("Atlantica Ariel's Grotto Ariel Joined")
    crystal_found = Has("Atlantica Below Deck Crystal Found")
    defeated_glut = Has("Atlantica Sunken Ship Defeated Glut")
    crystal_trident_placed = Has("Atlantica Ariel's Grotto Crystal Trident Placed")
    ariel_met_ursula = Has("Atlantica Undersea Garden Ariel Met Ursula")
    trident_stolen = Has("Atlantica Triton's Throne Trident Stolen")
    defeated_ursula = Has("Atlantica Ursula's Lair Defeated Ursula")
    defeated_giant_ursula = Has("Atlantica Triton's Throne Defeated Giant Ursula")
    crystal_trident = has_key_item_rule("Crystal Trident")

    return {
        "Atlantica Ariel's Grotto Ariel Joined": met_triton,
        "Atlantica Below Deck Crystal Found": ariel_joined,
        "Atlantica Sunken Ship Defeated Glut": crystal_found,
        "Atlantica Ariel's Grotto Crystal Trident Placed": defeated_glut & crystal_trident,
        "Atlantica Undersea Garden Ariel Met Ursula": crystal_trident_placed,
        "Atlantica Triton's Throne Trident Stolen": ariel_met_ursula,
        "Atlantica Sunken Ship Den of Tides Opened": trident_stolen,
        "Atlantica Triton's Throne Defeated Giant Ursula": defeated_ursula & Has("Mermaid Kick"),
        "Atlantica Ariel's Grotto Keyhole Sealed": defeated_giant_ursula,
    }


def build_rules() -> dict[str, Rule]:
    defeated_ursula = Has("Atlantica Ursula's Lair Defeated Ursula")
    defeated_giant_ursula = Has("Atlantica Triton's Throne Defeated Giant Ursula")
    keyhole_sealed = Has("Atlantica Ariel's Grotto Keyhole Sealed")

    return {
        "Atlantica Ursula's Lair Use Fire on Urchin Chest": defeated_ursula & Has("Progressive Fire"),
        "Atlantica Triton's Palace White Trinity Chest": Has("White Trinity"),
        "Atlantica Defeat Ursula I Mermaid Kick Event": defeated_ursula,
        "Atlantica Defeat Ursula II Thunder Event": defeated_giant_ursula,
        "Atlantica Seal Keyhole Crabclaw Event": keyhole_sealed,
        "Atlantica Undersea Gorge Blizzard Clam": Has("Progressive Blizzard"),
        "Atlantica Undersea Valley Fire Clam": Has("Progressive Fire"),
        "Atlantica Triton's Palace Thunder Clam": Has("Progressive Thunder"),
        "Atlantica Defeat Ursula II Ansem's Report 3": defeated_giant_ursula,
        "Atlantica Below Deck White Mushroom Stop x3 Reward": keyhole_sealed & Has("Progressive Stop"),
    }

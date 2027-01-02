from rule_builder.rules import Has, HasAll, Rule

from ._helpers import GLIDE, HIGH_JUMP, HIGH_JUMP_AND_GLIDE
from ._helpers import HIGH_JUMP_OR_GLIDE, by_difficulty, has_key_item_rule


def build_door_rules() -> dict[str, Rule]:
    defeated_sabor_at_tree_house = Has("Deep Jungle Tree House Defeated Sabor")
    defeated_clayton = Has("Deep Jungle Cliff Defeated Clayton")
    story_complete = Has("Deep Jungle Tent Story Complete")

    return {
        "Deep Jungle Tree House Cliff Entrance": defeated_sabor_at_tree_house,
        "Deep Jungle Tree House Climbing Trees Entrance": defeated_sabor_at_tree_house,
        "Deep Jungle Tree House Tunnel Entrance": defeated_sabor_at_tree_house,
        "Deep Jungle Cliff Waterfall Cavern Entrance": defeated_clayton,
        "Deep Jungle Tunnel Green Serpent Entrance": story_complete,
    }


def build_event_rules() -> dict[str, Rule]:
    slides = has_key_item_rule("Slide 1")
    met_jane = Has("Deep Jungle Tent Met Jane")
    showed_slides = Has("Deep Jungle Tent Showed Slides")
    vines_2_kerchak_scene = Has("Deep Jungle Vines 2 Kerchak Scene")
    tree_house_kerchak_scene = Has("Deep Jungle Tree House Kerchak Scene")
    kerchak_scene_aftermath = Has("Deep Jungle Camp Kerchak Scene Aftermath")
    camp_gorillas_saved = Has("Deep Jungle Camp Gorillas Saved")
    all_gorillas_saved = HasAll(
        "Deep Jungle Camp Gorillas Saved",
        "Deep Jungle Cliff Gorillas Saved",
        "Deep Jungle Tree House Gorillas Saved",
        "Deep Jungle Bamboo Thicket Gorillas Saved",
        "Deep Jungle Climbing Trees Gorillas Saved",
    )
    returned_after_gorillas = Has("Deep Jungle Tent Returned After Saving Gorillas")
    left_tent_after_gorillas = Has("Deep Jungle Camp Left Tent After Saving Gorillas")
    defeated_sabor_at_bamboo_thicket = Has("Deep Jungle Bamboo Thicket Defeated Sabor")
    returned_after_sabor = Has("Deep Jungle Camp Returned After Sabor")
    jane_rescued = Has("Deep Jungle Climbing Trees Jane Rescued")
    defeated_clayton = Has("Deep Jungle Cliff Defeated Clayton")
    keyhole_sealed = Has("Deep Jungle Cavern of Hearts Keyhole Sealed")

    return {
        "Deep Jungle Tent Showed Slides": met_jane & slides,
        "Deep Jungle Vines 2 Kerchak Scene": showed_slides,
        "Deep Jungle Tree House Kerchak Scene": vines_2_kerchak_scene,
        "Deep Jungle Camp Kerchak Scene Aftermath": tree_house_kerchak_scene,
        "Deep Jungle Camp Gorillas Saved": kerchak_scene_aftermath,
        "Deep Jungle Cliff Gorillas Saved": camp_gorillas_saved,
        "Deep Jungle Tree House Gorillas Saved": camp_gorillas_saved,
        "Deep Jungle Bamboo Thicket Gorillas Saved": camp_gorillas_saved,
        "Deep Jungle Climbing Trees Gorillas Saved": camp_gorillas_saved,
        "Deep Jungle Tent Returned After Saving Gorillas": all_gorillas_saved,
        "Deep Jungle Camp Left Tent After Saving Gorillas": returned_after_gorillas,
        "Deep Jungle Bamboo Thicket Defeated Sabor": left_tent_after_gorillas,
        "Deep Jungle Camp Returned After Sabor": defeated_sabor_at_bamboo_thicket,
        "Deep Jungle Climbing Trees Jane Rescued": returned_after_sabor,
        "Deep Jungle Cliff Defeated Clayton": jane_rescued,
        "Deep Jungle Cavern of Hearts Keyhole Sealed": defeated_clayton,
        "Deep Jungle Tent Story Complete": keyhole_sealed,
    }


def build_rules() -> dict[str, Rule]:
    met_jane = Has("Deep Jungle Tent Met Jane")
    defeated_sabor_at_bamboo_thicket = Has("Deep Jungle Bamboo Thicket Defeated Sabor")
    defeated_clayton = Has("Deep Jungle Cliff Defeated Clayton")
    keyhole_sealed = Has("Deep Jungle Cavern of Hearts Keyhole Sealed")
    story_complete = Has("Deep Jungle Tent Story Complete")

    hippos_lagoon_right_chest_rule = by_difficulty(
        beginner=HIGH_JUMP_AND_GLIDE,
        normal=HIGH_JUMP_OR_GLIDE,
        proud=True,
    )

    return {
        "Deep Jungle Climbing Trees Blue Trinity Chest": Has("Blue Trinity"),
        "Deep Jungle Cavern of Hearts White Trinity Chest": Has("White Trinity"),
        "Deep Jungle Camp Blue Trinity Chest": Has("Blue Trinity"),
        "Deep Jungle Tent Protect-G Event": met_jane,
        "Deep Jungle Defeat Sabor White Fang Event": defeated_sabor_at_bamboo_thicket,
        "Deep Jungle Defeat Clayton Cure Event": defeated_clayton,
        "Deep Jungle Seal Keyhole Jungle King Event": story_complete,
        "Deep Jungle Seal Keyhole Red Trinity Event": story_complete,
        "Deep Jungle Camp Hi-Potion Experiment": Has("Progressive Fire"),
        "Deep Jungle Camp Ether Experiment": Has("Progressive Blizzard"),
        "Deep Jungle Camp Replication Experiment": Has("Progressive Blizzard"),
        "Deep Jungle Cliff Save Gorillas": Has("Deep Jungle Cliff Gorillas Saved"),
        "Deep Jungle Tree House Save Gorillas": Has("Deep Jungle Tree House Gorillas Saved"),
        "Deep Jungle Camp Save Gorillas": Has("Deep Jungle Camp Gorillas Saved"),
        "Deep Jungle Bamboo Thicket Save Gorillas": Has("Deep Jungle Bamboo Thicket Gorillas Saved"),
        "Deep Jungle Climbing Trees Save Gorillas": Has("Deep Jungle Climbing Trees Gorillas Saved"),
        "Deep Jungle Cavern of Hearts Navi-G Piece Event": keyhole_sealed,
        "Deep Jungle Treetop Green Trinity": Has("Green Trinity"),
        "Deep Jungle Hippo's Lagoon Right Chest": hippos_lagoon_right_chest_rule,
        "Deep Jungle Tree House Rooftop Chest": by_difficulty(beginner=HIGH_JUMP, proud=True),
        "Deep Jungle Tree House Suspended Boat Chest": by_difficulty(beginner=GLIDE, proud=True),
        "Deep Jungle Camp White Mushroom Cure x3 Reward": story_complete & Has("Progressive Cure"),
        "Deep Jungle Tree House Pink Agaricus 100 Hits Reward": story_complete & Has("Progressive Aero", count=2) & HasAll("Progressive Stop", "Ragnarok"),
        "Deep Jungle Bamboo Thicket Black Ballade 4 Strikes Reward": story_complete,
    }

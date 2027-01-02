from rule_builder.rules import Has, HasAll, Rule

from ..Items import item_name_groups
from ._helpers import DEFENSIVE_TOOLS, X_WORLDS_4, X_WORLDS_8, has_key_item_rule


def build_door_rules() -> dict[str, Rule]:
    entry_pass = has_key_item_rule("Entry Pass")
    all_cups = HasAll(*sorted(item_name_groups["Cups"]))
    tried_to_push_stone = Has("Olympus Coliseum Lobby Tried to Push Stone")
    completed_phils_training = Has("Olympus Coliseum Phil's Training Training Complete")
    completed_preliminaries = Has("Olympus Coliseum Preliminaries Preliminiaries Complete")
    defeated_cerberus = Has("Olympus Coliseum Cerberus Defeated Cerberus")
    final_matches_rule = defeated_cerberus & all_cups & X_WORLDS_8

    return {
        "Olympus Coliseum Lobby Phil's Training Entrance": tried_to_push_stone,
        "Olympus Coliseum Lobby Preliminaries Entrance": completed_phils_training & entry_pass,
        "Olympus Coliseum Lobby Cerberus Entrance": completed_preliminaries,
        "Olympus Coliseum Lobby Phil Cup Entrance": defeated_cerberus & Has("Phil Cup"),
        "Olympus Coliseum Lobby Pegasus Cup Entrance": defeated_cerberus & Has("Pegasus Cup"),
        "Olympus Coliseum Lobby Hercules Cup Entrance": defeated_cerberus & Has("Hercules Cup") & X_WORLDS_4,
        "Olympus Coliseum Lobby Hades Cup Entrance": final_matches_rule & DEFENSIVE_TOOLS,
        "Olympus Coliseum Lobby Gold Match Entrance": final_matches_rule,
        "Olympus Coliseum Lobby Platinum Match Entrance": final_matches_rule,
    }


def build_event_rules() -> dict[str, Rule]:
    completed_phils_training = Has("Olympus Coliseum Phil's Training Training Complete")
    defeated_cerberus = Has("Olympus Coliseum Cerberus Defeated Cerberus")
    spoke_to_cloud = Has("Olympus Coliseum Coliseum Gates Spoke to Cloud")
    defeated_cloud_in_hercules_cup = Has("Olympus Coliseum Hercules Cup Defeated Cloud")
    defeated_yuffie = Has("Olympus Coliseum Hades Cup Defeated Yuffie")
    defeated_behemoth = Has("Olympus Coliseum Hades Cup Defeated Behemoth")
    defeated_cerberus_hades_cup = Has("Olympus Coliseum Hades Cup Defeated Cerberus")
    defeated_cloud_and_leon = HasAll(
        "Olympus Coliseum Hades Cup Defeated Cloud",
        "Olympus Coliseum Hades Cup Defeated Leon",
    )
    defeated_hades = Has("Olympus Coliseum Hades Cup Defeated Hades")

    return {
        "Olympus Coliseum Coliseum Gates Met Hades": completed_phils_training,
        "Olympus Coliseum Coliseum Gates Spoke to Cloud": defeated_cerberus,
        "Olympus Coliseum Coliseum Gates Exit Cutscene": spoke_to_cloud,
        "Olympus Coliseum Hercules Cup Defeated Hercules": defeated_cloud_in_hercules_cup,
        "Olympus Coliseum Hades Cup Defeated Behemoth": defeated_yuffie,
        "Olympus Coliseum Hades Cup Defeated Cerberus": defeated_behemoth,
        "Olympus Coliseum Hades Cup Defeated Cloud": defeated_cerberus_hades_cup,
        "Olympus Coliseum Hades Cup Defeated Leon": defeated_cerberus_hades_cup,
        "Olympus Coliseum Hades Cup Defeated Hades": defeated_cloud_and_leon,
        "Olympus Coliseum Hades Cup Defeated Rock Titan": defeated_hades,
    }


def build_rules() -> dict[str, Rule]:
    completed_phils_training = Has("Olympus Coliseum Phil's Training Training Complete")
    met_hades = Has("Olympus Coliseum Coliseum Gates Met Hades")
    defeated_cerberus = Has("Olympus Coliseum Cerberus Defeated Cerberus")
    spoke_to_cloud = Has("Olympus Coliseum Coliseum Gates Spoke to Cloud")
    completed_phil_cup = Has("Olympus Coliseum Phil Cup Complete")
    completed_pegasus_cup = HasAll(
        "Olympus Coliseum Pegasus Cup Defeated Leon",
        "Olympus Coliseum Pegasus Cup Defeated Yuffie",
    )
    defeated_cloud_in_hercules_cup = Has("Olympus Coliseum Hercules Cup Defeated Cloud")
    completed_hercules_cup = Has("Olympus Coliseum Hercules Cup Defeated Hercules")
    defeated_yuffie = Has("Olympus Coliseum Hades Cup Defeated Yuffie")
    defeated_behemoth = Has("Olympus Coliseum Hades Cup Defeated Behemoth")
    defeated_cerberus_hades_cup = Has("Olympus Coliseum Hades Cup Defeated Cerberus")
    defeated_cloud_and_leon = HasAll(
        "Olympus Coliseum Hades Cup Defeated Cloud",
        "Olympus Coliseum Hades Cup Defeated Leon",
    )
    defeated_hades = Has("Olympus Coliseum Hades Cup Defeated Hades")
    completed_hades_cup = Has("Olympus Coliseum Hades Cup Defeated Rock Titan")
    defeated_ice_titan = Has("Olympus Coliseum Gold Match Defeated Ice Titan")
    defeated_sephiroth = Has("Olympus Coliseum Platinum Match Defeated Sephiroth")

    return {
        "Olympus Coliseum Coliseum Gates Right Blue Trinity Chest": Has("Blue Trinity"),
        "Olympus Coliseum Coliseum Gates Left Blue Trinity Chest": Has("Blue Trinity"),
        "Olympus Coliseum Coliseum Gates White Trinity Chest": Has("White Trinity"),
        "Olympus Coliseum Coliseum Gates Blizzara Chest": Has("Progressive Blizzard", count=2),
        "Olympus Coliseum Coliseum Gates Blizzaga Chest": Has("Progressive Blizzard", count=3),
        "Olympus Coliseum Coliseum Gates Green Trinity": Has("Green Trinity"),
        "Olympus Coliseum Clear Phil's Training Thunder Event": completed_phils_training,
        "Olympus Coliseum Coliseum Gates Entry Pass Event": met_hades,
        "Olympus Coliseum Lobby Hero's License Event": defeated_cerberus,
        "Olympus Coliseum Defeat Cerberus Inferno Band Event": defeated_cerberus,
        "Olympus Coliseum Cloud Sonic Blade Event": spoke_to_cloud,
        "Complete Phil Cup": completed_phil_cup,
        "Complete Phil Cup Solo": completed_phil_cup,
        "Complete Phil Cup Time Trial": completed_phil_cup,
        "Complete Pegasus Cup": completed_pegasus_cup,
        "Complete Pegasus Cup Solo": completed_pegasus_cup,
        "Complete Pegasus Cup Time Trial": completed_pegasus_cup,
        "Hercules Cup Defeat Cloud Event": defeated_cloud_in_hercules_cup,
        "Hercules Cup Yellow Trinity Event": completed_hercules_cup,
        "Complete Hercules Cup": completed_hercules_cup,
        "Complete Hercules Cup Solo": completed_hercules_cup,
        "Complete Hercules Cup Time Trial": completed_hercules_cup,
        "Olympus Coliseum Olympia Chest": completed_phil_cup & completed_pegasus_cup & completed_hercules_cup,
        "Hades Cup Defeat Yuffie Event": defeated_yuffie,
        "Hades Cup Defeat Behemoth Event": defeated_behemoth,
        "Hades Cup Defeat Cerberus Event": defeated_cerberus_hades_cup,
        "Hades Cup Defeat Cloud and Leon Event": defeated_cloud_and_leon,
        "Hades Cup Defeat Hades Event": defeated_hades,
        "Olympus Coliseum Defeat Hades Ansem's Report 8": defeated_hades,
        "Olympus Coliseum Gates Purple Jar After Defeating Hades": defeated_hades,
        "Complete Hades Cup": completed_hades_cup,
        "Complete Hades Cup Solo": completed_hades_cup,
        "Complete Hades Cup Time Trial": completed_hades_cup,
        "Olympus Coliseum Defeat Ice Titan Diamond Dust Event": defeated_ice_titan,
        "Olympus Coliseum Defeat Sephiroth Ansem's Report 12": defeated_sephiroth,
        "Olympus Coliseum Defeat Sephiroth One-Winged Angel Event": defeated_sephiroth,
    }

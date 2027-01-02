from rule_builder.rules import Has, HasAll, HasAny, HasAnyCount, HasGroup, Rule

from ._helpers import BASIC_TOOLS, DEFENSIVE_TOOLS, X_WORLDS_8, ALWAYS_TRUE
from ._helpers import by_difficulty, has_all_magic_lvx_rule, has_offensive_magic_rule


def build_boss_rules() -> dict[str, Rule]:
    basic_tools_on_beginner = by_difficulty(beginner=BASIC_TOOLS, normal=True)
    guard_below_minimal = by_difficulty(beginner=Has("Guard"), minimal=True)
    kurt_zisa_magic = by_difficulty(
        beginner=Has("Progressive Blizzard", count=3),
        normal=HasAnyCount({
            "Progressive Blizzard": 2,
            "Progressive Fire": 3,
            "Progressive Thunder": 3,
            "Progressive Gravity": 3,
        }),
        proud=HasAnyCount({
            "Progressive Blizzard": 1,
            "Progressive Fire": 2,
            "Progressive Thunder": 2,
            "Progressive Gravity": 2,
        }),
        minimal=(
            HasAny("Progressive Fire", "Progressive Thunder", "Progressive Gravity")
            | (HasGroup("Spells") & HasAll("Mushu", "Genie", "Dumbo"))
        ),
    )
    offensive_magic = has_offensive_magic_rule()
    phantom_magic = by_difficulty(
        beginner=has_all_magic_lvx_rule(3),
        normal=has_all_magic_lvx_rule(2),
        proud=HasAll("Progressive Fire", "Progressive Blizzard", "Progressive Thunder", "Progressive Stop"),
        minimal=(
            HasAny("Progressive Fire", "Progressive Blizzard")
            & HasAny("Progressive Fire", "Progressive Thunder")
            & HasAny("Progressive Thunder", "Progressive Blizzard")
            & Has("Progressive Stop")
        ),
    )
    leaf_bracer_below_proud = by_difficulty(beginner=Has("Leaf Bracer"), proud=True)
    gravity_on_beginner = by_difficulty(beginner=Has("Progressive Gravity"), normal=True)

    return {
        "Guard Armor": basic_tools_on_beginner,
        "Opposite Armor": basic_tools_on_beginner,
        "Crank Tower": basic_tools_on_beginner,
        "Trickmaster": basic_tools_on_beginner,
        "Leon (1st District)": ALWAYS_TRUE,
        "Cerberus (After Prelims)": basic_tools_on_beginner,
        "Behemoth (Hades Cup)": basic_tools_on_beginner,
        "Cerberus (Hades Cup)": basic_tools_on_beginner,
        "Leon (Pegasus Cup)": basic_tools_on_beginner,
        "Yuffie (Pegasus Cup)": basic_tools_on_beginner,
        "Cloud (Hercules Cup)": basic_tools_on_beginner,
        "Hercules": basic_tools_on_beginner,
        "Yuffie (Hades Cup)": basic_tools_on_beginner,
        "Cloud (Hades Cup)": basic_tools_on_beginner,
        "Leon (Hades Cup)": basic_tools_on_beginner,
        "Hades": basic_tools_on_beginner,
        "Rock Titan": basic_tools_on_beginner,
        "Ice Titan": basic_tools_on_beginner & DEFENSIVE_TOOLS & X_WORLDS_8 & guard_below_minimal,
        "Sephiroth": basic_tools_on_beginner & DEFENSIVE_TOOLS & X_WORLDS_8,
        "Sabor (Tree House)": ALWAYS_TRUE,
        "Sabor (Bamboo Thicket)": basic_tools_on_beginner,
        "Clayton": basic_tools_on_beginner,
        "Pot Centipede": basic_tools_on_beginner,
        "Cave of Wonders Guardian": basic_tools_on_beginner,
        "Jafar": basic_tools_on_beginner,
        "Genie Jafar": basic_tools_on_beginner,
        "Kurt Zisa": basic_tools_on_beginner & DEFENSIVE_TOOLS & X_WORLDS_8 & kurt_zisa_magic,
        "Selphie": ALWAYS_TRUE,
        "Tidus": ALWAYS_TRUE,
        "Wakka": ALWAYS_TRUE,
        "Riku (Destiny Islands)": ALWAYS_TRUE,
        "Parasite Cage (Bowels)": basic_tools_on_beginner,
        "Parasite Cage (Stomach)": basic_tools_on_beginner,
        "Glut": ALWAYS_TRUE,
        "Ursula": basic_tools_on_beginner & offensive_magic,
        "Giant Ursula": basic_tools_on_beginner & offensive_magic,
        "Oogie Boogie": basic_tools_on_beginner,
        "Oogie's Manor": basic_tools_on_beginner,
        "Anti-Sora": basic_tools_on_beginner,
        "Captain Hook": basic_tools_on_beginner,
        "Phantom": basic_tools_on_beginner & phantom_magic & leaf_bracer_below_proud,
        "Riku": basic_tools_on_beginner,
        "Maleficent": basic_tools_on_beginner,
        "Dragon Maleficent": basic_tools_on_beginner,
        "Ansem-Riku": basic_tools_on_beginner,
        "Behemoth": basic_tools_on_beginner,
        "Unknown": basic_tools_on_beginner & DEFENSIVE_TOOLS & X_WORLDS_8 & gravity_on_beginner,
        "Chernabog": basic_tools_on_beginner,
        "Ansem (First Fight)": DEFENSIVE_TOOLS,
        "Darkside (End of the World)": DEFENSIVE_TOOLS,
        "Ansem (Second Fight)": DEFENSIVE_TOOLS,
    }

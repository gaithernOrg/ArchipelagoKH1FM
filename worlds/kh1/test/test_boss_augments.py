from . import KH1TestBase
from ..Data import ENEMY_AUGMENT_BOSSES, ENEMY_AUGMENT_HEARTLESS, ENEMY_AUGMENT_SUPERBOSSES

BOSS_AUGMENT_NAMES = ["enraged", "warding", "hunting", "meteor"]


class TestBossAugmentsOff(KH1TestBase):
    options = {
        "enemy_augments": True,
        "boss_augments": False,
    }

    def test_no_boss_has_an_augment(self) -> None:
        enemy_augments = self.world.get_enemy_augments()
        for character_id in ENEMY_AUGMENT_BOSSES.values():
            self.assertNotIn(str(character_id), enemy_augments)


class TestBossAugmentsOn(KH1TestBase):
    options = {
        "enemy_augments": False,
        "boss_augments": True,
    }

    def test_every_boss_has_a_boss_augment(self) -> None:
        enemy_augments = self.world.get_enemy_augments()
        for character_id in ENEMY_AUGMENT_BOSSES.values():
            self.assertIn(enemy_augments[str(character_id)], BOSS_AUGMENT_NAMES)

    def test_no_heartless_has_an_augment(self) -> None:
        enemy_augments = self.world.get_enemy_augments()
        for character_id in ENEMY_AUGMENT_HEARTLESS.values():
            self.assertNotIn(str(character_id), enemy_augments)


class TestSuperbossAugmentsOff(KH1TestBase):
    options = {
        "boss_augments": True,
        "superboss_augments": False,
    }

    def test_superbosses_have_no_augment(self) -> None:
        enemy_augments = self.world.get_enemy_augments()
        for boss, character_id in ENEMY_AUGMENT_BOSSES.items():
            if boss in ENEMY_AUGMENT_SUPERBOSSES:
                self.assertNotIn(str(character_id), enemy_augments)
            else:
                self.assertIn(str(character_id), enemy_augments)


class TestOnlyMeteor(KH1TestBase):
    options = {
        "boss_augments": True,
        "enraged_augment": False,
        "warding_augment": False,
        "hunting_augment": False,
        "meteor_augment": True,
    }

    def test_every_boss_has_meteor(self) -> None:
        enemy_augments = self.world.get_enemy_augments()
        for character_id in ENEMY_AUGMENT_BOSSES.values():
            self.assertEqual(enemy_augments[str(character_id)], "meteor")


class TestNoBossAugmentsAllowed(KH1TestBase):
    options = {
        "boss_augments": True,
        "enraged_augment": False,
        "warding_augment": False,
        "hunting_augment": False,
        "meteor_augment": False,
    }

    def test_boss_augments_are_turned_off(self) -> None:
        self.assertFalse(self.world.options.boss_augments)
        enemy_augments = self.world.get_enemy_augments()
        for character_id in ENEMY_AUGMENT_BOSSES.values():
            self.assertNotIn(str(character_id), enemy_augments)

"""昆仑世界五域回归：创世域 / 演化域 / 事件域 / 快照域 / 重放域。"""
import unittest

from kunlun_world import KunlunWorld, Realm, _clamp


class GenesisDomain(unittest.TestCase):
    """创世域：九境齐备，种子定初始，昆仑本体灵气恒满。"""

    def test_nine_realms_created(self):
        w = KunlunWorld(42)
        self.assertEqual(len(w.realms), 9)
        self.assertIn("昆仑本体", w.realms)

    def test_genesis_deterministic_by_seed(self):
        self.assertEqual(KunlunWorld(7).digest(), KunlunWorld(7).digest())
        self.assertNotEqual(KunlunWorld(7).digest(), KunlunWorld(8).digest())

    def test_kunlun_body_full_qi(self):
        w = KunlunWorld(123)
        self.assertEqual(w.realms["昆仑本体"].qi, 100)


class EvolutionDomain(unittest.TestCase):
    """演化域：元会推进确定性，tick 数精确。"""

    def test_tick_count_exact(self):
        w = KunlunWorld(42)
        self.assertEqual(w.tick(10), 10)
        self.assertEqual(w.tick_count, 10)

    def test_tick_deterministic(self):
        a, b = KunlunWorld(42), KunlunWorld(42)
        a.tick(5)
        b.tick(5)
        self.assertEqual(a.digest(), b.digest())

    def test_same_seed_different_ticks_differ(self):
        a, b = KunlunWorld(42), KunlunWorld(42)
        a.tick(3)
        b.tick(4)
        self.assertNotEqual(a.digest(), b.digest())


class EventDomain(unittest.TestCase):
    """事件域：在册事件生效，未知类型与不存在境被拒。"""

    def test_inject_known_event_applies(self):
        w = KunlunWorld(42)
        before = w.realms["玄圃"].qi
        record = w.inject("灵潮", "玄圃")
        self.assertEqual(record["type"], "灵潮")
        self.assertGreaterEqual(w.realms["玄圃"].qi, before)  # 灵潮只增不减（含上限截断）

    def test_unknown_event_type_rejected(self):
        w = KunlunWorld(42)
        with self.assertRaises(ValueError):
            w.inject("陨石撞境", "玄圃")

    def test_unknown_realm_rejected(self):
        w = KunlunWorld(42)
        with self.assertRaises(KeyError):
            w.inject("灵潮", "不存在的境")

    def test_event_order_recorded(self):
        w = KunlunWorld(42)
        w.inject("灵潮", "玄圃")
        w.inject("地动", "弱水")
        self.assertEqual([e["realm"] for e in w._events], ["玄圃", "弱水"])


class SnapshotDomain(unittest.TestCase):
    """快照域：同态同摘；状态被改则摘要变。"""

    def test_digest_stable_without_mutation(self):
        w = KunlunWorld(42)
        w.tick(2)
        self.assertEqual(w.digest(), w.digest())

    def test_digest_sensitive_to_state_change(self):
        w = KunlunWorld(42)
        d1 = w.digest()
        w.realms["玄圃"].qi = 99
        self.assertNotEqual(w.digest(), d1)

    def test_clamp_bounds(self):
        self.assertEqual(_clamp(150, 0, 100), 100)
        self.assertEqual(_clamp(-5, 0, 100), 0)


class ReplayDomain(unittest.TestCase):
    """重放域：同种同事件序，重放逐位一致；异种必异。"""

    def _timeline(self, seed):
        w = KunlunWorld(seed)
        w.tick(3)
        w.inject("灵潮", "玄圃")
        w.tick(2)
        w.inject("地动", "弱水")
        w.tick(1)
        return w, list(w._events)

    def test_replay_matches_original(self):
        original, events = self._timeline(42)
        rebuilt = KunlunWorld.replay(42, events, original.tick_count)
        self.assertEqual(rebuilt.digest(), original.digest())

    def test_replay_different_seed_differs(self):
        original, events = self._timeline(42)
        rebuilt = KunlunWorld.replay(43, events, original.tick_count)
        self.assertNotEqual(rebuilt.digest(), original.digest())

    def test_tampered_event_log_manifests_on_replay(self):
        """篡改现形：事件序被删改后重放，摘要必不一致，当场现形。"""
        original, events = self._timeline(42)
        tampered = [dict(e) for e in events]
        tampered[0]["type"] = "地动"  # 偷换历史事件
        rebuilt = KunlunWorld.replay(42, tampered, original.tick_count)
        self.assertNotEqual(rebuilt.digest(), original.digest())

    def test_realm_bounds_hold(self):
        w = KunlunWorld(42)
        for _ in range(50):
            w.inject("洞天开启", "瑶池")
        self.assertLessEqual(w.realms["瑶池"].qi, 100)


def selftest():
    """冒烟自检：创世→推进→注入→重放 一条龙。"""
    w = KunlunWorld(42)
    w.tick(3)
    w.inject("灵潮", "玄圃")
    rebuilt = KunlunWorld.replay(42, list(w._events), w.tick_count)
    assert rebuilt.digest() == w.digest()
    print("selftest ok")


if __name__ == "__main__":
    selftest()
    unittest.main()

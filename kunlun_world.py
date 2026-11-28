"""昆仑世界 —— 确定性世界状态内核（kunlun-world）

道统出处：昆仑为万山之祖，洞天所系；世界者，状态与演化之容器。
工程映射：纯标准库的确定性世界状态机——创世（种子定初始境）、
演化（元会推进）、事件注入、快照摘要；同种同事件序，重放逐位一致。

# 生长记录 2026-11-28：内核 v0.1 落地，五域回归全绿
"""

import hashlib
import json
import random

# 事件类型与其对境的作用方向：灵气增减、稳固增减
_EVENT_EFFECTS = {
    "灵潮": {"qi": +8, "stability": 0},
    "地动": {"qi": -5, "stability": -6},
    "生灵迁入": {"qi": -2, "stability": +3},
    "洞天开启": {"qi": +12, "stability": -2},
    "灵脉枯竭": {"qi": -10, "stability": -4},
}

_QI_MIN, _QI_MAX = 0, 100
_STABILITY_MIN, _STABILITY_MAX = 0, 100


def _clamp(value, low, high):
    return max(low, min(high, value))


class Realm:
    """境：世界的基本单元，有灵气与稳固二性。"""

    def __init__(self, name, qi, stability):
        self.name = name
        self.qi = _clamp(qi, _QI_MIN, _QI_MAX)
        self.stability = _clamp(stability, _STABILITY_MIN, _STABILITY_MAX)

    def to_dict(self):
        return {"name": self.name, "qi": self.qi, "stability": self.stability}


class KunlunWorld:
    """昆仑世界：种子创世、元会推进、事件演化、快照可验。"""

    def __init__(self, seed):
        self.seed = seed
        self.tick_count = 0
        self._rng = random.Random(seed)
        self._events = []          # 已施加的事件序（重放依据）
        self.realms = {}
        self._genesis()

    # ---- 创世域 ----
    def _genesis(self):
        """创世：九境按种子定灵气，昆仑本体居中，灵气最盛。"""
        names = ["昆仑本体", "玄圃", "阆风", "樊桐", "弱水", "炎火", "玉山", "醴泉", "瑶池"]
        for name in names:
            qi = 40 + self._rng.randint(0, 30)
            if name == "昆仑本体":
                qi = _QI_MAX
            stability = 55 + self._rng.randint(0, 25)
            self.realms[name] = Realm(name, qi, stability)

    # ---- 事件域 ----
    def inject(self, event_type, realm_name):
        """注入事件：类型必须在册，境必须存在；记录进事件序。"""
        if event_type not in _EVENT_EFFECTS:
            raise ValueError(f"未知事件类型：{event_type}（在册：{'、'.join(_EVENT_EFFECTS)}）")
        if realm_name not in self.realms:
            raise KeyError(f"境不存在：{realm_name}")
        effect = _EVENT_EFFECTS[event_type]
        realm = self.realms[realm_name]
        realm.qi = _clamp(realm.qi + effect["qi"], _QI_MIN, _QI_MAX)
        realm.stability = _clamp(realm.stability + effect["stability"], _STABILITY_MIN, _STABILITY_MAX)
        self._events.append({"tick": self.tick_count, "type": event_type, "realm": realm_name})
        return self._events[-1]

    # ---- 演化域 ----
    def tick(self, n=1):
        """元会推进：每元会诸境灵气自然流转（种子驱动，确定性）。"""
        for _ in range(n):
            for realm in self.realms.values():
                drift = self._rng.randint(-2, 2)
                realm.qi = _clamp(realm.qi + drift, _QI_MIN, _QI_MAX)
            self.tick_count += 1
        return self.tick_count

    # ---- 快照域 ----
    def snapshot(self):
        """快照：确定性 canonical 结构（键排序），不含随机态。"""
        return {
            "seed": self.seed,
            "tick": self.tick_count,
            "events": list(self._events),
            "realms": {name: self.realms[name].to_dict() for name in sorted(self.realms)},
        }

    def digest(self):
        """快照摘要：SHA-256(canonical JSON)，同态同摘，异态异摘。"""
        canonical = json.dumps(self.snapshot(), sort_keys=True, ensure_ascii=False,
                               separators=(",", ":"))
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    # ---- 重放域 ----
    @classmethod
    def replay(cls, seed, events, ticks):
        """重放：同种同事件序，逐位重建世界，摘要必须与原世界一致。"""
        world = cls(seed)
        timeline = sorted(events, key=lambda e: (e["tick"],))
        for event in timeline:
            while world.tick_count < event["tick"]:
                world.tick()
            world.inject(event["type"], event["realm"])
        world.tick(max(0, ticks - world.tick_count))
        return world

    def describe(self):
        return {
            "name": "kunlun-world",
            "role": "确定性世界状态内核",
            "realms": len(self.realms),
            "tick": self.tick_count,
            "events": len(self._events),
        }

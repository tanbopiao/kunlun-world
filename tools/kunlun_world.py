#!/usr/bin/env python3
"""昆仑世界 CLI：创世、推进、注入事件、快照摘要、重放核验。

用法：
  python tools/kunlun_world.py genesis --seed 42
  python tools/kunlun_world.py tick --seed 42 --ticks 10
  python tools/kunlun_world.py event --seed 42 --ticks 5 --event 灵潮 --realm 玄圃
  python tools/kunlun_world.py replay --seed 42 --events-file events.json --ticks 5
"""

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kunlun_world import KunlunWorld


def build_world(args):
    world = KunlunWorld(args.seed)
    world.tick(args.ticks)
    if getattr(args, "event", None):
        world.inject(args.event, args.realm)
    return world


def main():
    parser = argparse.ArgumentParser(description="昆仑世界 · 确定性世界状态内核")
    sub = parser.add_subparsers(dest="cmd", required=True)

    def common(p):
        p.add_argument("--seed", type=int, default=42)
        p.add_argument("--ticks", type=int, default=0)

    common(sub.add_parser("genesis", help="创世并出快照摘要"))
    common(sub.add_parser("tick", help="推进元会后出摘要"))

    p = sub.add_parser("event", help="推进后注入事件再出摘要")
    common(p)
    p.add_argument("--event", required=True)
    p.add_argument("--realm", required=True)

    p = sub.add_parser("replay", help="按事件序重放并核验摘要")
    common(p)
    p.add_argument("--events-file", required=True, help="事件序 JSON 文件")

    args = parser.parse_args()

    if args.cmd == "replay":
        with open(args.events_file, encoding="utf-8") as f:
            events = json.load(f)
        world = KunlunWorld.replay(args.seed, events, args.ticks)
        print(f"重放完成：tick={world.tick_count}，事件 {len(events)} 笔")
        print("摘要：", world.digest())
        return

    world = build_world(args)
    print(f"tick={world.tick_count} 境数={len(world.realms)}")
    print("摘要：", world.digest())
    for name in sorted(world.realms):
        r = world.realms[name]
        print(f"  {name}：灵气 {r.qi} 稳固 {r.stability}")


if __name__ == "__main__":
    main()

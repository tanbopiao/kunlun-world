"""昆仑世界示例：创世 → 推进 → 注入事件 → 重放核验。

运行：python examples/example.py
"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from kunlun_world import KunlunWorld

# 1) 创世：种子定九境
world = KunlunWorld(42)
print("创世九境：", "、".join(sorted(world.realms)))
print("创世摘要：", world.digest()[:16], "…")

# 2) 推进三个元会，注入两笔事件
world.tick(3)
world.inject("灵潮", "玄圃")
world.tick(2)
world.inject("地动", "弱水")
world.tick(1)
print(f"演化至第 {world.tick_count} 元会，事件 {len(world._events)} 笔")
print("演化摘要：", world.digest()[:16], "…")

# 3) 重放：同种同事件序，逐位重建
rebuilt = KunlunWorld.replay(42, list(world._events), world.tick_count)
same = rebuilt.digest() == world.digest()
print("重放一致：", same)
assert same

print("概览：", world.describe())

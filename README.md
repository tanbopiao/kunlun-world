# kunlun-world 昆仑世界

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
溯源锚定之上的确定性世界状态内核：种子创世、元会演化、事件注入、快照可验、重放逐位一致。

｜火斗云智AIOS

## 定名语义

- 道统出处：昆仑为万山之祖，洞天所系；世界者，状态与演化之容器
- 工程映射：纯标准库的确定性世界状态机——同种同事件序，重放逐位一致

## 这是什么

一个纯标准库的世界状态内核：九境按种子创世，元会推进灵气流转，事件（灵潮、地动、生灵迁入、洞天开启、灵脉枯竭）确定性改写诸境，任意时刻可出快照摘要；给定同样的种子与事件序，重放出的世界与原世界逐位一致——「历史可重演」是本内核的第一契约。

## 道统映射

| 道统名 | 内核对象 | 职责 |
|--------|----------|------|
| 创世 | `KunlunWorld.__init__` | 种子定九境，昆仑本体灵气恒满 |
| 演化 | `tick` | 元会推进，灵气自然流转，种子驱动确定性 |
| 事件 | `inject` | 在册事件改写诸境，未知类型与不存在境被拒 |
| 快照 | `snapshot / digest` | canonical 结构＋SHA-256 摘要，同态同摘 |
| 重放 | `replay` | 按事件序重建世界，摘要必须与原世界一致 |

## 快速开始

```python
from kunlun_world import KunlunWorld

world = KunlunWorld(42)
world.tick(3)
world.inject("灵潮", "玄圃")
world.tick(1)

rebuilt = KunlunWorld.replay(42, list(world._events), world.tick_count)
rebuilt.digest() == world.digest()  # True：历史可重演
```

命令行：

```bash
python tools/kunlun_world.py genesis --seed 42
python tools/kunlun_world.py event --seed 42 --ticks 5 --event 灵潮 --realm 玄圃
python tools/kunlun_world.py replay --seed 42 --events-file events.json --ticks 5
```

## 设计约定

- 纯标准库，无第三方依赖；随机性全部由种子驱动的 `random.Random` 承载。
- 事件类型在册管理，未知类型与不存在境一律拒绝，不静默。
- 灵气与稳固均有界（0–100），事件与漂移越界即截断。
- 快照为键排序的 canonical 结构，摘要对任何状态变化敏感。

## 回归

`regression.md` 登记回归铁律（创世、演化、事件、快照、重放五域契约）。运行：

```bash
python3 -m unittest discover -s . -p "test_*.py"
```

## 许可证

MIT Licensed

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is kunlun-world?**
kunlun-world 昆仑世界 (kunlun-world) — 溯源锚定之上的确定性世界状态内核：种子创世、元会演化、事件注入、快照可验、重放逐位一致。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
# 安装与使用见 README 快速开始节
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)

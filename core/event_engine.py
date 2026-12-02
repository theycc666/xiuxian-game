import json
import os
import random

EVENT_PATH = os.path.join(os.path.dirname(__file__), "..", "config", "events.json")

def load_events():
    with open(EVENT_PATH, "r", encoding="utf-8") as f:
        return json.load(f)["events"]

def pick_event(events):
    """按权重随机抽一个事件"""
    total = sum(e["weight"] for e in events)
    roll = random.uniform(0, total)
    acc = 0
    for e in events:
        acc += e["weight"]
        if roll <= acc:
            return e
    return events[-1]

def apply_effect(player, effect):
    """把事件效果作用到玩家身上，返回描述文本"""
    msgs = []
    if "exp" in effect:
        player.add_exp(effect["exp"])
        msgs.append(f"修为 {effect['exp']:+d}")
    if "lifespan" in effect:
        player.consume_lifespan(-effect["lifespan"])
        msgs.append(f"寿元 {effect['lifespan']:+d}")
    if "item" in effect:
        player.add_item(effect["item"])
        msgs.append(f"获得【{effect['item']}】")
    if "combat" in effect:
        c = effect["combat"]
        # 最简战斗：纯随机对比，后面再升级
        player_power = 20 + player.realm_index * 15
        if player_power + random.randint(-10, 10) >= c["enemy_power"]:
            player.add_exp(c["reward_exp"])
            msgs.append(f"你击败了妖兽，修为 +{c['reward_exp']}")
        else:
            player.consume_lifespan(5)
            msgs.append("你不敌妖兽，负伤而归，寿元 -5")
    return "，".join(msgs) if msgs else "无事发生。"
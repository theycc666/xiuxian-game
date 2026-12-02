import json
import os
import random

CONFIG_PATH = os.path.join(os.path.dirname(__file__), "..", "config", "realms.json")

def load_realms():
    with open(CONFIG_PATH, "r", encoding="utf-8") as f:
        return json.load(f)["realms"]

def get_current_realm(player, realms):
    return realms[player.realm_index]

def cultivate(player, realms):
    """闭关修炼：涨修为，扣寿元"""
    realm = get_current_realm(player, realms)
    gain = 20 + player.realm_index * 10
    player.add_exp(gain)
    player.consume_lifespan(1)
    return f"你闭关一年，修为 +{gain}，寿元 -1。"

def attempt_breakthrough(player, realms):
    """尝试突破：修为满才可尝试"""
    realm = get_current_realm(player, realms)
    if player.realm_index >= len(realms) - 1:
        return "你已至当前版本最高境界。", False

    if player.exp < realm["exp_required"]:
        need = realm["exp_required"] - player.exp
        return f"修为不足，还差 {need} 点，无法突破。", False

    rate = realm["base_breakthrough"]
    player.consume_lifespan(2)

    if random.random() < rate:
        player.realm_index += 1
        player.exp = 0
        new_realm = realms[player.realm_index]
        player.max_lifespan = new_realm["lifespan"]
        player.lifespan = min(player.lifespan + 20, player.max_lifespan)
        return f"突破成功！你踏入【{new_realm['name']}】，寿元上限提升。", True
    else:
        loss = realm["exp_required"] // 3
        player.add_exp(-loss)
        return f"突破失败，修为 -{loss}，寿元 -2。", False
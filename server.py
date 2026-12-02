from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from core.story import get_node, get_random_event, EXPLORE_EVENTS, PAVILION_EVENTS, MARKET_EVENTS
import os
import uvicorn
import random
import threading
import webbrowser
import sys

if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = os.path.dirname(os.path.abspath(__file__))

app = FastAPI()
player_db = {}

@app.get("/", response_class=HTMLResponse)
async def read_root():
    file_path = os.path.join(base_path, "templates", "index.html")
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()

class PlayerCreate(BaseModel):
    name: str
    race: str
    path: str
    attrs: dict

@app.post("/api/create")
async def create_player(player: PlayerCreate):
    base_attr = {
        "体魄": 5 + player.attrs.get("constitution", 0),
        "灵力": 5 + player.attrs.get("spirit", 0),
        "神识": 5 + player.attrs.get("mind", 0),
        "悟性": 5 + player.attrs.get("wisdom", 0),
        "气运": 5 + player.attrs.get("luck", 0),
        "魅力": 5 + player.attrs.get("charm", 0),
        "心境": 10,
        "业障": 0,
        "灵石": 10
    }

    player_db[player.name] = {
        "name": player.name, "race": player.race, "path": player.path,
        "spirit_root": "三灵根", "days_left": 30, "current_node": "opening",
        "realm": "凡人", "exp": 0, "inventory": [], "tags": [], "attributes": base_attr,
        "last_event_id": "" 
    }
    return {"status": "success", "spirit_root": "三灵根"}

@app.get("/api/story/{player_name}")
async def get_story(player_name: str):
    player = player_db.get(player_name)
    if not player: return {"error": "玩家不存在"}
    
    if player["days_left"] <= 0: player["days_left"] = 30

    node = get_node(player["current_node"])
    
    if player["current_node"] == "random_explore":
        available = [e for e in EXPLORE_EVENTS if e["id"] != player.get("last_event_id")]
        if not available: available = EXPLORE_EVENTS
        node = random.choice(available)
        player["last_event_id"] = node["id"]
    elif player["current_node"] == "random_pavilion":
        available = [e for e in PAVILION_EVENTS if e["id"] != player.get("last_event_id")]
        if not available: available = PAVILION_EVENTS
        node = random.choice(available)
        player["last_event_id"] = node["id"]
    elif player["current_node"] == "random_market":
        available = [e for e in MARKET_EVENTS if e["id"] != player.get("last_event_id")]
        if not available: available = MARKET_EVENTS
        node = random.choice(available)
        player["last_event_id"] = node["id"]

    exp_needed = {"凡人": 100, "炼气一层": 300, "炼气二层": 600, "炼气三层": 1200, "筑基下品": 2000, "筑基中品": 3500, "筑基极品": 5000, "金丹一品": 8000, "元婴期": 15000, "化神期": 30000}
    player["exp_needed"] = exp_needed.get(player["realm"], 9999999)
    
    choices = []
    for c in node["choices"]:
        if c["id"] == "breakthrough" and player["exp"] < player["exp_needed"]:
            continue
        choices.append(c)
    
    return {
        "title": node.get("title", "未知"), "description": node["text"], "choices": choices, "days_left": player["days_left"], 
        "player_state": {"realm": player["realm"], "spirit_root": player["spirit_root"], "attributes": player["attributes"], "inventory": player["inventory"], "tags": player["tags"], "exp": player["exp"], "exp_needed": player["exp_needed"]}
    }

class ChoiceAction(BaseModel):
    player_name: str
    choice_id: str

@app.post("/api/choose")
async def make_choice(action: ChoiceAction):
    player = player_db.get(action.player_name)
    if not player: return {"error": "玩家不存在"}
    
    if player["current_node"] == "main_hub":
        if action.choice_id == "go_cave":
            player["days_left"] = max(0, player["days_left"] - 3)
            player["exp"] += 30
            player["current_node"] = "cave_rest"
            return {"status": "success"}
        elif action.choice_id == "go_market":
            player["current_node"] = "market"
            return {"status": "success"}
        elif action.choice_id == "go_pavilion":
            player["current_node"] = "pavilion"
            return {"status": "success"}
        elif action.choice_id == "go_explore":
            player["current_node"] = "explore_forest"
            return {"status": "success"}
        elif action.choice_id == "go_hall":
            player["current_node"] = "hall"
            return {"status": "success"}

    node = get_node(player["current_node"])
    if player["current_node"] == "random_explore":
        node = next((e for e in EXPLORE_EVENTS if e["id"] == player["last_event_id"]), EXPLORE_EVENTS[0])
    elif player["current_node"] == "random_pavilion":
        node = next((e for e in PAVILION_EVENTS if e["id"] == player["last_event_id"]), PAVILION_EVENTS[0])
    elif player["current_node"] == "random_market":
        node = next((e for e in MARKET_EVENTS if e["id"] == player["last_event_id"]), MARKET_EVENTS[0])
    
    choice = next((c for c in node["choices"] if c["id"] == action.choice_id), None)
    if not choice: return {"error": "非法的选项ID"}
    
    effect = choice.get("effect", {})
    player["days_left"] = max(0, player["days_left"] - effect.get("days_cost", 0))
    
    if "exp_gain" in effect: player["exp"] += effect["exp_gain"]
    if "items" in effect:
        for item in effect["items"]: player["inventory"].append(item)
    if "attr_changes" in effect:
        for k, v in effect["attr_changes"].items(): player["attributes"][k] = max(0, player["attributes"].get(k, 0) + v)
    if "tags" in effect:
        for tag in effect["tags"]:
            if tag not in player["tags"]: player["tags"].append(tag)

    # 战斗结算（重点修复：打赢了正确跳转节点，打输了给出反馈并回城）
    if "battle" in effect:
        enemy = effect["battle"]["enemy_power"]
        body = player["attributes"].get("体魄", 0)
        spirit = player["attributes"].get("灵力", 0)
        mind = player["attributes"].get("神识", 0)
        
        # 策略1：如果你神识足够高，你可以看破敌人的弱点，大幅降低难度
        if mind >= enemy * 0.8:
            enemy_power_real = enemy * 0.5
            breakthrough_msg_prefix = "【看破】你以强大的神识洞察了敌人的破绽！"
        else:
            enemy_power_real = enemy
            breakthrough_msg_prefix = ""
            
        # 策略2：受气运影响，有几率打出暴击
        luck = player["attributes"].get("气运", 0)
        if random.random() < (0.1 + luck * 0.01):
            player_power = (body + spirit) * 2.0
            breakthrough_msg_prefix += "【暴击】你爆发出了超越极限的力量！"
        else:
            player_power = body + spirit + (mind / 2)
            
        if player_power >= enemy_power_real:
            player["exp"] += 50
            player["attributes"]["灵石"] = player["attributes"].get("灵石", 0) + 20
            player["current_node"] = choice.get("next_node", "main_hub")
            return {"status": "success", "breakthrough_msg": f"{breakthrough_msg_prefix} 战斗胜利！你斩杀了敌人。"}
        else:
            player["attributes"]["心境"] = max(0, player["attributes"].get("心境", 0) - 5)
            player["days_left"] = max(0, player["days_left"] - 2)
            player["current_node"] = "main_hub"
            return {"status": "success", "breakthrough_msg": "你战败了，深受重伤，逃回了洞府。"}

    if effect.get("breakthrough"):
        realms = ["凡人", "炼气一层", "炼气二层", "炼气三层", "筑基下品", "筑基中品", "筑基极品", "金丹一品", "元婴期", "化神期"]
        idx = realms.index(player["realm"]) if player["realm"] in realms else 0
        
        # 判定是否达到最高境界，触发飞升（取消掉breakthrough_msg，直接进入剧情）
        if idx == len(realms) - 1:
            player["current_node"] = "ascension_choice"
            return {"status": "success"} 

        # 普通突破
        if random.random() < 0.8 and idx < len(realms) - 1:
            player["realm"] = realms[idx + 1]
            player["exp"] = 0
            player["attributes"]["体魄"] += 10
            player["attributes"]["灵力"] += 10
            player["current_node"] = "breakthrough_success"
            return {"status": "success", "breakthrough_msg": f"【天降异象】你成功突破至 {player['realm']}！"}
        else:
            player["days_left"] = max(0, player["days_left"] - 3)
            player["attributes"]["心境"] -= 5
            player["current_node"] = "breakthrough_fail"
            return {"status": "success", "breakthrough_msg": "突破失败，气血逆流，你吐出一口鲜血。"}

def open_browser():
    webbrowser.open("http://127.0.0.1:8000")

if __name__ == "__main__":
    print("服务器正在启动... 请稍候。")
    threading.Timer(1.5, open_browser).start()
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))

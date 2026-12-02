import random

# ================= 庞大的修仙事件池（分为不同场景） =================

# 1. 野外探索事件池 (包含各种奇遇、杀机、红颜)
EXPLORE_EVENTS = [
    {
        "id": "e1", "title": "迷雾森林·深处",
        "text": "你看到两个修士正在围攻一条巨大的白蛇。白蛇已经奄奄一息，但它的腹部似乎有金光闪烁——那是即将成型的妖兽内丹！",
        "choices": [
            {"id": "e1a", "text": "A. 鹬蚌相争，渔翁得利，连人带蛇一起抢！", "next_node": "main_hub", "effect": {"battle": {"enemy_power": 30}, "exp_gain": 40, "tags": ["杀伐果断"], "attr_changes": {"业障": 10}}},
            {"id": "e1b", "text": "B. 出手帮他们击杀白蛇，分一杯羹。", "next_node": "main_hub", "effect": {"exp_gain": 30, "tags": ["结交"]}},
            {"id": "e1c", "text": "C. 悄悄离开，不蹚浑水。", "next_node": "main_hub", "effect": {}}
        ]
    },
    {
        "id": "e2", "title": "荒野·救人",
        "text": "你听到远处传来女子的呼救声。跑去一看，几个流氓正在欺负一个修仙家族的少女。",
        "choices": [
            {"id": "e2a", "text": "A. 拔剑相助，英雄救美！", "next_node": "main_hub", "effect": {"battle": {"enemy_power": 25}, "tags": ["红颜"], "attr_changes": {"魅力": 3}, "items": [{"name": "少女的香囊", "rarity": "uncommon"}]}},
            {"id": "e2b", "text": "B. 事不关己，高高挂起。", "next_node": "main_hub", "effect": {"attr_changes": {"心境": -3}}}
        ]
    },
    {
        "id": "e3", "title": "官道·遇袭",
        "text": "你在赶路时，被一个蒙面修士拦住了去路。“交出储物袋，饶你不死！”",
        "choices": [
            {"id": "e3a", "text": "A. 杀了他！", "next_node": "main_hub", "effect": {"battle": {"enemy_power": 20}, "exp_gain": 20, "attr_changes": {"业障": 5}}},
            {"id": "e3b", "text": "B. 给他十块灵石，破财消灾。", "next_node": "main_hub", "effect": {"attr_changes": {"灵石": -10, "心境": -2}}}
        ]
    },
    {
        "id": "e4", "title": "上古洞府",
        "text": "你在悬崖下发现了一处被藤蔓遮蔽的洞府。推开石门，里面是一具白骨，白骨手中紧紧攥着一个储物袋。",
        "choices": [
            {"id": "e4a", "text": "A. 拜了拜白骨，拿走储物袋。", "next_node": "main_hub", "effect": {"items": [{"name": "神秘储物袋", "rarity": "epic"}], "tags": ["奇遇"]}},
            {"id": "e4b", "text": "B. 仔细检查四周，看看有没有机关。", "next_node": "main_hub", "condition": {"mind_min": 12}, "effect": {"items": [{"name": "隐藏阵法", "rarity": "rare"}], "tags": ["细致"]}}
        ]
    },
    {
        "id": "e5", "title": "灵气潮汐",
        "text": "你突然感觉到前方出现了一股强烈的灵气潮汐，似乎是有什么天材地宝出世了！但灵气潮汐也引来了大量的妖兽。",
        "choices": [
            {"id": "e5a", "text": "A. 富贵险中求，冲过去抢夺！", "next_node": "main_hub", "effect": {"days_cost": 2, "battle": {"enemy_power": 45}, "exp_gain": 80, "items": [{"name": "天地灵果", "rarity": "legendary"}]}},
            {"id": "e5b", "text": "B. 太危险了，我可不想成为妖兽的口粮。", "next_node": "main_hub", "effect": {"days_cost": 1}}
        ]
    },
    {
        "id": "e6", "title": "落难老道",
        "text": "你遇到一个衣衫褴褛的老道士，他向你讨口水喝，说可以传你一门法术作为报答。",
        "choices": [
            {"id": "e6a", "text": "A. 给他水，接受传承。", "next_node": "main_hub", "effect": {"attr_changes": {"灵力": 2}, "tags": ["机缘"]}},
            {"id": "e6b", "text": "B. 骗他是尿，拔腿就跑。", "next_node": "main_hub", "effect": {"attr_changes": {"业障": 5}, "tags": ["恶人"]}}
        ]
    },
    {
        "id": "e7", "title": "鬼市阴风",
        "text": "你误入一处鬼市，周围全是遮蔽面容的黑袍修士。有人在叫卖带血的筑基丹。",
        "choices": [
            {"id": "e7a", "text": "A. 拿出所有灵石，买下那颗带血的丹药。", "next_node": "main_hub", "effect": {"attr_changes": {"灵石": -50, "心境": -2}, "exp_gain": 80, "tags": ["百无禁忌"]}},
            {"id": "e7b", "text": "B. 赶紧离开这个诡异的地方。", "next_node": "main_hub"}
        ]
    },
    {
        "id": "e8", "title": "天降杀机",
        "text": "两名筑基期修士斗法，余波震碎了周围的树木，一块巨大的碎石朝你砸来！",
        "choices": [
            {"id": "e8a", "text": "A. 运起灵力硬抗！", "next_node": "e8_win", "effect": {"battle": {"enemy_power": 40}, "attr_changes": {"体魄": 2}, "exp_gain": 20}},
            {"id": "e8b", "text": "B. 狼狈地往旁边一滚。", "next_node": "e8_coward", "effect": {"attr_changes": {"心境": -1}}}
        ]
    },
    {
        "id": "e8_win", "title": "绝境·机缘",
        "text": "你硬抗下碎石，虽然浑身是血，但你惊讶地发现，那碎石内部竟然包裹着一块散发着微光的晶石。",
        "choices": [
            {"id": "e8w1", "text": "A. 取走晶石，赶紧离开这个是非之地。", "next_node": "main_hub", "effect": {"items": [{"name": "不知名晶石", "rarity": "epic"}], "exp_gain": 30}}
        ]
    },
    {
        "id": "e8_coward", "title": "劫后余生",
        "text": "你连滚带爬地躲开，虽然保住了命，但身上被划出多道血痕，看起来极其狼狈。",
        "choices": [
            {"id": "e8c1", "text": "A. 长舒一口气，赶紧回洞府。", "next_node": "main_hub", "effect": {"attr_changes": {"心境": 1}}}
        ]
    },
    {
        "id": "e9", "title": "灵狐报恩",
        "text": "你救下了一只被捕兽夹困住的白狐，白狐竟然口吐人言，说它祖上曾是九尾天狐。",
        "choices": [
            {"id": "e9a", "text": "A. 帮它解开夹子。", "next_node": "e9_win", "effect": {"tags": ["妖族恩人"]}},
            {"id": "e9b", "text": "B. 剥下它的皮毛去换钱。", "next_node": "main_hub", "effect": {"attr_changes": {"灵石": 30, "业障": 10}}}
        ]
    },
    {
        "id": "e9_win", "title": "灵狐的报答",
        "text": "白狐伤好后，从嘴里吐出一颗发光的珠子：“这是我的内丹精华，恩公请收下。”",
        "choices": [
            {"id": "e9w1", "text": "A. 收下珠子。", "next_node": "main_hub", "effect": {"items": [{"name": "灵狐内丹", "rarity": "epic"}], "exp_gain": 30}}
        ]
    },

    # 事件10：洗髓池
    {
        "id": "e10", "title": "洗髓池",
        "text": "你在深山中寻找到了一个天然形成的洗髓池，但池水剧毒无比，周围寸草不生。",
        "choices": [
            {"id": "e10a", "text": "A. 咬咬牙，跳进去洗髓。", "next_node": "e10_win", "effect": {"days_cost": 2, "attr_changes": {"体魄": 5, "心境": -3}, "tags": ["大毅力"]}},
            {"id": "e10b", "text": "B. 不冒这个险，离开。", "next_node": "main_hub"}
        ]
    },
    {
        "id": "e10_win", "title": "洗髓池·异变",
        "text": "你忍着剧痛在毒池中熬过两天，不仅体魄大涨，还意外发现池底有一具妖兽骸骨，你从骸骨中拔出了一根完好无损的骨刺。",
        "choices": [
            {"id": "e10w1", "text": "A. 收起骨刺，离开此地。", "next_node": "main_hub", "effect": {"items": [{"name": "毒蛟骨刺", "rarity": "epic"}], "exp_gain": 40}}
        ]
    },

    # 事件11：迷阵
    {
        "id": "e11", "title": "迷阵",
        "text": "你在森林中迷路了，这似乎是一个天然的迷阵。你感觉到神识受到了压制。",
        "choices": [
            {"id": "e11a", "text": "A. 强行用神识破阵。", "next_node": "e11_win", "condition": {"mind_min": 10}, "effect": {"attr_changes": {"神识": -2, "悟性": 2}, "exp_gain": 30}},
            {"id": "e11b", "text": "B. 瞎走碰运气。", "next_node": "e11_lose", "effect": {"days_cost": 3, "attr_changes": {"心境": -2}}}
        ]
    },
    {
        "id": "e11_win", "title": "破阵·感悟",
        "text": "你利用强大的神识强行撕开了迷阵的缺口。在破阵的一瞬间，你似乎捕捉到了一丝天地法则的轨迹。",
        "choices": [
            {"id": "e11w1", "text": "A. 盘腿坐下，巩固感悟。", "next_node": "main_hub", "effect": {"exp_gain": 50, "attr_changes": {"悟性": 1}}}
        ]
    },
    {
        "id": "e11_lose", "title": "迷阵·深渊",
        "text": "你像个无头苍蝇一样乱转了三天，不仅灵力耗尽，心境也变得极其烦躁。",
        "choices": [
            {"id": "e11l1", "text": "A. 终于找到了出口，狼狈逃出。", "next_node": "main_hub"}
        ]
    },

    # 事件12：魔修洞府
    {
        "id": "e12", "title": "魔修洞府",
        "text": "你发现了一个魔修的废弃洞府，里面阴气森森，似乎有一门残忍的功法。",
        "choices": [
            {"id": "e12a", "text": "A. 修炼魔功，走捷径！", "next_node": "e12_win", "effect": {"attr_changes": {"业障": 20, "灵力": 10}, "tags": ["入魔"]}},
            {"id": "e12b", "text": "B. 毁了它，正道之光。", "next_node": "main_hub", "effect": {"attr_changes": {"心境": 5}, "tags": ["正道"]}}
        ]
    },
    {
        "id": "e12_win", "title": "魔功·反噬",
        "text": "你开始修炼那门魔功，强大的力量涌入体内，但你的双眼开始泛红，脑海中不断回荡着疯狂的嘶吼。你勉强压制住了反噬。",
        "choices": [
            {"id": "e12w1", "text": "A. 停止修炼，稳住心神。", "next_node": "main_hub", "effect": {"exp_gain": 100, "attr_changes": {"业障": 10}}}
        ]
    },
        # 事件13：黑市交易
    {
        "id": "e13", "title": "黑市交易",
        "text": "你乔装打扮进入了一个地下黑市。一个神秘人拉住你，说他有一批刚从大宗门抢来的丹药，低价卖给你。",
        "choices": [
            {"id": "e13a", "text": "A. 贪便宜，花光灵石买下。", "next_node": "e13_win", "effect": {"attr_changes": {"灵石": -30}}},
            {"id": "e13b", "text": "B. 怕是仙人跳，拒绝离开。", "next_node": "main_hub"}
        ]
    },
    {
        "id": "e13_win", "title": "黑市·验货",
        "text": "你带着丹药回到洞府，打开一看，竟然全是极品“聚气丹”，这下赚大了！",
        "choices": [
            {"id": "e13w1", "text": "A. 吞下丹药，修为大涨。", "next_node": "main_hub", "effect": {"exp_gain": 80, "items": [{"name": "极品聚气丹", "rarity": "epic"}]}}
        ]
    },

    # 事件14：妖兽攻城
    {
        "id": "e14", "title": "兽潮来袭",
        "text": "远处传来震耳欲聋的兽吼，无数低阶妖兽正疯狂冲击坊市的防御阵法。你被卷入了守城战。",
        "choices": [
            {"id": "e14a", "text": "A. 拔剑杀妖，赚取贡献！", "next_node": "e14_win", "effect": {"battle": {"enemy_power": 35}}},
            {"id": "e14b", "text": "B. 趁乱逃走。", "next_node": "main_hub", "effect": {"attr_changes": {"心境": -5}}}
        ]
    },
    {
        "id": "e14_win", "title": "守城·战利品",
        "text": "你浴血奋战，斩杀了数头妖兽。坊市守卫队长递给你一个储物袋：“干得好，这是你的报酬。”",
        "choices": [
            {"id": "e14w1", "text": "A. 收下报酬。", "next_node": "main_hub", "effect": {"attr_changes": {"灵石": 50}, "exp_gain": 60}}
        ]
    },

    # 事件15：清剿邪修
    {
        "id": "e15", "title": "清剿邪修",
        "text": "你在野外发现了一个正在吸取凡人精血的邪修，他的修为比你略高。",
        "choices": [
            {"id": "e15a", "text": "A. 斩妖除魔！", "next_node": "e15_win", "effect": {"battle": {"enemy_power": 45}, "tags": ["正道"]}},
            {"id": "e15b", "text": "B. 视而不见，绕道走。", "next_node": "main_hub", "effect": {"attr_changes": {"业障": 5}}}
        ]
    },
    {
        "id": "e15_win", "title": "战后·搜刮",
        "text": "邪修被你斩杀，那些被他吸干的凡人早已化为枯骨。你在他身上找到了一枚储物戒。",
        "choices": [
            {"id": "e15w1", "text": "A. 拿走储物戒。", "next_node": "main_hub", "effect": {"items": [{"name": "邪修储物戒", "rarity": "rare"}], "exp_gain": 70, "attr_changes": {"业障": -5}}}
        ]
    },

    # 事件16：天降雷劫
    {
        "id": "e16", "title": "天降雷劫",
        "text": "你走在路上，突然天空中乌云密布，一道天雷毫无征兆地劈向你！（如果是气运极低，这就是纯粹的倒霉）",
        "choices": [
            {"id": "e16a", "text": "A. 强行用灵力抵挡。", "next_node": "e16_win", "effect": {"battle": {"enemy_power": 30}}},
            {"id": "e16b", "text": "B. 往旁边躲闪。", "next_node": "main_hub", "effect": {"attr_changes": {"体魄": -2}}}
        ]
    },
    {
        "id": "e16_win", "title": "雷劫·淬体",
        "text": "你硬生生扛下了天雷，虽然浑身焦黑，但雷劫竟然帮你淬炼了一部分肉身杂质。",
        "choices": [
            {"id": "e16w1", "text": "A. 借此机会，巩固根基。", "next_node": "main_hub", "effect": {"attr_changes": {"体魄": 5, "灵力": 2}, "exp_gain": 50}}
        ]
    },

    # 事件17：偶遇古碑
    {
        "id": "e17", "title": "偶遇古碑",
        "text": "你在荒郊野外看到了一块字迹模糊的古碑，上面似乎记载着某种残缺的功法。",
        "choices": [
            {"id": "e17a", "text": "A. 静心参悟（消耗3天）。", "next_node": "e17_win", "effect": {"days_cost": 3, "attr_changes": {"悟性": 1}}},
            {"id": "e17b", "text": "B. 拿锤子砸开看看有没有宝贝。", "next_node": "main_hub", "effect": {"attr_changes": {"心境": -2}}}
        ]
    },
    {
        "id": "e17_win", "title": "古碑·顿悟",
        "text": "你参悟了三天，终于从残缺的文字中顿悟了一丝天道法则，你的神识也变得更加敏锐。",
        "choices": [
         {"id": "e17w1", "text": "A. 起身离开。", "next_node": "main_hub", "effect": {"exp_gain": 60, "attr_changes": {"神识": 2}}}
        ]
    }
]
# 2. 藏经阁事件池
PAVILION_EVENTS = [
    # 事件p1：古老玉简
    {
        "id": "p1", "title": "藏经阁·古籍",
        "text": "你在一堆废弃的玉简中，找到了一枚几乎碎裂的玉简。上面的文字极为晦涩。",
        "choices": [
            {"id": "p1a", "text": "A. 强行用神识探查，哪怕头痛欲裂。", "next_node": "p1_win", "effect": {"days_cost": 3, "attr_changes": {"神识": -2}, "exp_gain": 50}},
            {"id": "p1b", "text": "B. 放弃，这东西不是我现在能碰的。", "next_node": "main_hub"}
        ]
    },
    {
        "id": "p1_win", "title": "古籍·残篇",
        "text": "你强忍着脑海中的刺痛，终于看清了玉简上的几个古字。这竟然是一门残缺的秘术，虽然不能直接修炼，但极大地拓宽了你的眼界。",
        "choices": [
            {"id": "p1w1", "text": "A. 将秘术记在脑海里，离开。", "next_node": "main_hub", "effect": {"items": [{"name": "残缺秘术", "rarity": "rare"}], "attr_changes": {"悟性": 3}}}
        ]
    },

    # 事件p2：扫地老翁
    {
        "id": "p2", "title": "藏经阁·扫地老翁",
        "text": "你在藏经阁看书时，那个扫地的老翁突然停在你面前，看着你手里的书。",
        "choices": [
            {"id": "p2a", "text": "A. 恭敬地请教老翁。", "next_node": "p2_win", "effect": {"days_cost": 2, "tags": ["尊师重道"]}},
            {"id": "p2b", "text": "B. 不理他，继续看书。", "next_node": "main_hub", "effect": {"exp_gain": 10}}
        ]
    },
    {
        "id": "p2_win", "title": "老翁的指点",
        "text": "老翁看着你，随意点拨了你几句。你听完如遭雷击，困扰你多日的修炼瓶颈竟然有了松动的迹象！",
        "choices": [
            {"id": "p2w1", "text": "A. 拜谢老翁。", "next_node": "main_hub", "effect": {"attr_changes": {"悟性": 5, "心境": 3}, "exp_gain": 20}}
        ]
    },

    # 事件p3：偷看禁书
    {
        "id": "p3", "title": "藏经阁·禁书区",
        "text": "你趁着看守打瞌睡，溜进了藏经阁的禁书区。这里摆放着一些被封印的魔道功法。",
        "choices": [
            {"id": "p3a", "text": "A. 偷偷翻开一本《血煞大法》。", "next_node": "p3_win", "effect": {"days_cost": 2}},
            {"id": "p3b", "text": "B. 觉得不妥，赶紧溜出去。", "next_node": "main_hub"}
        ]
    },
    {
        "id": "p3_win", "title": "禁书·诱惑",
        "text": "你翻开《血煞大法》，一股浓烈的血腥味扑面而来。虽然功法残忍，但里面的一种灵力运转技巧却让你茅塞顿开。",
        "choices": [
            {"id": "p3w1", "text": "A. 只学技巧，不修魔功。", "next_node": "main_hub", "effect": {"exp_gain": 60, "attr_changes": {"灵力": 3, "业障": 2}}},
            {"id": "p3w2", "text": "B. 沉迷其中，直接开练。", "next_node": "main_hub", "effect": {"exp_gain": 150, "attr_changes": {"灵力": 8, "业障": 20}, "tags": ["入魔"]}}
        ]
    }
]

# 3. 坊市交易事件池
MARKET_EVENTS = [
    # 事件m1：坊市捡漏（买铁剑）
    {
        "id": "m1", "title": "坊市·捡漏",
        "text": "在一个偏僻的摊位，你看到一柄生锈的铁剑。摊主不识货，只卖十块灵石。你认出那可能是千年前某位大能的本命飞剑。",
        "choices": [
            {"id": "m1a", "text": "A. 不动声色地买下。", "next_node": "m1_win", "effect": {"attr_changes": {"灵石": -10}}},
            {"id": "m1b", "text": "B. 怕是陷阱，不买。", "next_node": "main_hub"}
        ]
    },
    {
        "id": "m1_win", "title": "捡漏·认主",
        "text": "你回到洞府，用灵力催动铁剑，锈迹斑驳剥落，露出一抹寒光。剑身内部竟然封印着一道微弱的剑意！",
        "choices": [
            {"id": "m1w1", "text": "A. 尝试沟通剑意。", "next_node": "main_hub", "effect": {"items": [{"name": "残破的飞剑", "rarity": "epic"}], "attr_changes": {"灵力": 5}}}
        ]
    },

    # 事件m2：坊市恶霸（强买强卖）
    {
        "id": "m2", "title": "坊市·恶霸",
        "text": "一个纨绔少爷看中了你身上的储物袋，带着几个狗腿子把你围住：“把东西留下，大爷我可以免你一死。”",
        "choices": [
            {"id": "m2a", "text": "A. 拔剑教训他们！", "next_node": "m2_win", "effect": {"battle": {"enemy_power": 30}}},
            {"id": "m2b", "text": "B. 惹不起，交钱了事。", "next_node": "main_hub", "effect": {"attr_changes": {"灵石": -20, "心境": -3}}}
        ]
    },
    {
        "id": "m2_win", "title": "恶霸·反杀",
        "text": "你一剑砍翻了那个纨绔少爷，狗腿子们吓得四散而逃。你从他身上搜刮出一只品质极高的储物袋。",
        "choices": [
            {"id": "m2w1", "text": "A. 拿了东西赶紧跑路。", "next_node": "main_hub", "effect": {"attr_changes": {"灵石": 40}, "items": [{"name": "精致的储物袋", "rarity": "rare"}], "exp_gain": 30}}
        ]
    },

    # 事件m3：地下拍卖会（截胡/抢夺）
    {
        "id": "m3", "title": "地下拍卖会",
        "text": "你混入了一个地下拍卖会。台上正在拍卖一颗散发幽光的定魂珠。突然，几个黑衣魔修冲了进来，开始抢夺宝物！",
        "choices": [
            {"id": "m3a", "text": "A. 趁乱抢夺定魂珠！", "next_node": "m3_win", "effect": {"battle": {"enemy_power": 45}}},
            {"id": "m3b", "text": "B. 趁乱逃出拍卖会。", "next_node": "main_hub", "effect": {"attr_changes": {"心境": -2}}}
        ]
    },
    {
        "id": "m3_win", "title": "拍卖会·大丰收",
        "text": "你趁乱抢走了定魂珠，还在黑吃黑的混乱中捡漏了一个被踩碎的储物袋。",
        "choices": [
            {"id": "m3w1", "text": "A. 迅速遁走。", "next_node": "main_hub", "effect": {"items": [{"name": "定魂珠", "rarity": "legendary"}, {"name": "散落的灵石", "rarity": "rare"}], "attr_changes": {"灵石": 20}, "exp_gain": 50}}
        ]
    },

    # 事件m4：遇到神秘的炼丹师
    {
        "id": "m4", "title": "神秘炼丹师",
        "text": "一个浑身药草味的神秘老头拉住你，说他新炼了一炉丹药，但缺一味药引，如果你愿意去城外找，他愿意付你高额报酬。",
        "choices": [
            {"id": "m4a", "text": "A. 答应去寻找药引。", "next_node": "m4_win", "effect": {"days_cost": 2}},
            {"id": "m4b", "text": "B. 怀疑他是骗子，拒绝。", "next_node": "main_hub"}
        ]
    },
    {
        "id": "m4_win", "title": "炼丹师的报酬",
        "text": "你辛苦找回了药引，老头非常满意，不仅给了你一大笔灵石，还塞给你一瓶新炼制的丹药。",
        "choices": [
            {"id": "m4w1", "text": "A. 收下报酬。", "next_node": "main_hub", "effect": {"attr_changes": {"灵石": 50}, "items": [{"name": "神秘丹药", "rarity": "epic"}], "exp_gain": 40}}
        ]
    },

    # 事件m5：黑市杀手
    {
        "id": "m5", "title": "黑市·杀手",
        "text": "一个满脸杀气的黑衣人拦住了你：“有人出钱买你的命。不过……如果你愿意出双倍的价钱，我可以告诉你雇主是谁。”",
        "choices": [
            {"id": "m5a", "text": "A. 花钱买情报！", "next_node": "m5_win", "effect": {"attr_changes": {"灵石": -30}}},
            {"id": "m5b", "text": "B. 拔剑杀了他，不需要知道雇主！", "next_node": "m5_fight", "effect": {"battle": {"enemy_power": 40}}}
        ]
    },
    {
        "id": "m5_win", "title": "黑市·真相",
        "text": "你交了双倍的钱，黑衣人告诉你，买你命的是之前那个被你教训过的纨绔少爷。你默默记下了这笔仇。",
        "choices": [
            {"id": "m5w1", "text": "A. 离开黑市。", "next_node": "main_hub", "effect": {"tags": ["得知仇人"]}}
        ]
    },
    {
        "id": "m5_fight", "title": "杀手·反杀",
        "text": "你出手果断，将杀手斩杀。虽然没问出雇主是谁，但你在杀手身上摸出了一块天衡宗低级弟子的令牌。",
        "choices": [
            {"id": "m5f1", "text": "A. 拿走令牌。", "next_node": "main_hub", "effect": {"items": [{"name": "天衡宗令牌", "rarity": "rare"}], "exp_gain": 50, "attr_changes": {"业障": 5}}}
        ]
    }
]
# ================= 固定剧情节点 =================
STORY_NODES = {
    "opening": {
        "title": "七玄门·山门",
        "text": "清晨的薄雾还未散去，七玄门山门前已经排起了长龙。今天是一年一度测灵根的日子。\n\n你身前是一个衣着华贵的少爷，身后是几个神色紧张的平民。前方的高台上，一块巨大的青色灵石正散发着微光。",
        "choices": [
            {"id": "test_root", "text": "A. 稳住心神，走上前去测灵根。", "next_node": "test_result"},
            {"id": "observe_test", "text": "B. 先在旁边观察一下别人的情况。", "next_node": "observe_test"},
            {"id": "bribe_elder", "text": "C. 偷偷塞给长老一袋灵石，求他帮忙。", "next_node": "bribe_success", "effect": {"attr_changes": {"灵石": -5}, "tags": ["投机取巧"]}}
        ]
    },
    "observe_test": {
        "title": "七玄门·山门",
        "text": "你看到那个华贵少爷把手放上去，灵石爆发出刺眼的蓝光——是极品水灵根！长老们喜笑颜开，当场收为内门弟子。\n\n而一个瘦弱的平民女孩上去，灵石只闪了一下就暗淡了，她直接被赶下了台，蹲在路边哭泣。",
        "choices": [
            {"id": "test_root", "text": "A. 轮到你了，硬着头皮上去。", "next_node": "test_result"},
            {"id": "help_girl", "text": "B. 走过去安慰那个被淘汰的女孩。", "next_node": "help_girl"}
        ]
    },
    "help_girl": {
        "title": "七玄门·山脚",
        "text": "女孩名叫婉儿。她告诉你，她父母双亡，本指望修仙改变命运，现在一切都完了。\n\n你看着她楚楚可怜的样子，心生怜悯。",
        "choices": [
            {"id": "give_money", "text": "A. 把身上的几块碎银塞给她。", "next_node": "test_result", "effect": {"attr_changes": {"灵石": -5, "魅力": 2}, "tags": ["善心"]}},
            {"id": "ignore_girl", "text": "B. 修仙界弱肉强食，不必多管闲事。", "next_node": "test_result", "effect": {"tags": ["冷酷"]}}
        ]
    },
    "bribe_success": {
        "title": "测灵台·暗箱操作",
        "text": "长老不动声色地收下了灵石，悄悄递给你一颗“瞒天珠”。\n\n“待会儿把手放上去，捏碎它。灵石会显示双灵根。不过若是被宗主看破，你我都得死。”",
        "choices": [
            {"id": "use_trick", "text": "A. 富贵险中求！捏碎瞒天珠。", "next_node": "test_cheat_success", "effect": {"tags": ["瞒天过海"]}},
            {"id": "give_up", "text": "B. 太吓人了，老实测吧。", "next_node": "test_result"}
        ]
    },
    "test_cheat_success": {
        "title": "测灵台",
        "text": "你深吸一口气，捏碎了珠子。测灵石瞬间爆发出刺眼的蓝光——双灵根！\n\n周围一片惊呼。长老满意地点了点头，直接把你分到了内门！",
        "choices": [
            {"id": "enter_inner", "text": "A. 进入内门。", "next_node": "main_hub", "effect": {"tags": ["内门弟子"], "attr_changes": {"灵石": 50}}}
        ]
    },
    "test_result": {
        "title": "测灵台",
        "text": "你深吸一口气，将手放在测灵石上。灵石亮起微弱的杂色光芒。长老摇了摇头：“三灵根，资质平平。去外门当个杂役吧。”",
        "choices": [
            {"id": "go_sect", "text": "A. 拜谢长老，进入七玄门。", "next_node": "main_hub", "effect": {"attr_changes": {"灵石": 10}, "tags": ["七玄门弟子"]}},
            {"id": "refuse_sect", "text": "B. 觉得外门弟子太屈才，转身下山做散修。", "next_node": "wanderer_start", "effect": {"tags": ["散修"]}}
        ]
    },
    "wanderer_start": {
        "title": "落霞城·城郊",
        "text": "你没有选择加入宗门，而是来到了凡人聚居的落霞城。你花光了积蓄，在城郊租下了一间漏风的破洞府。散修的生涯，注定充满艰辛。",
        "choices": [
            {"id": "enter_hub", "text": "A. 开始你的散修生涯。", "next_node": "main_hub"}
        ]
    },

    # ================= 主界面 =================
    "main_hub": {
        "title": "修仙界·主界",
        "text": "你回到了自己的洞府。你可以选择去不同的地方历练，或者在这里打坐休息。",
        "choices": [
            {"id": "go_pavilion", "text": "A. 前往【藏经阁】（学习功法，增加悟性与修为）", "next_node": "pavilion"},
            {"id": "go_hall", "text": "B. 前往【宗门大殿】（接取任务，赚灵石）", "next_node": "hall"},
            {"id": "go_explore", "text": "C. 走出洞府，在【野外探索】（遭遇奇遇、战斗、红颜）", "next_node": "explore_forest"},
            {"id": "go_cave", "text": "D. 留在【洞府修炼】（消耗时间，增加修为）", "next_node": "cave_rest"},
            {"id": "go_market", "text": "E. 前往【坊市交易】（买卖法宝、丹药）", "next_node": "market"},
            {"id": "breakthrough", "text": "F. 【渡劫突破】尝试突破当前境界瓶颈！", "next_node": "try_breakthrough", "condition": {"exp_max": True}},
            {"id": "meditate", "text": "G. 盘腿打坐,吐纳天地灵气(消耗1天,修为+15)", "next_node": "main_hub", "effect": {"days_cost": 1, "exp_gain": 15}}
        ]
    },

    # ================= 子场景 =================
    "pavilion": {
        "title": "藏经阁",
        "text": "你走进了藏经阁。书架上摆满了各种残缺的玉简。你可以在此研读功法。",
        "choices": [
            {"id": "read_basic", "text": "A. 翻阅基础功法（消耗2天，修为+20，悟性+1）", "next_node": "main_hub", "effect": {"days_cost": 2, "exp_gain": 20, "attr_changes": {"悟性": 1}}},
            {"id": "back", "text": "B. 离开藏经阁。", "next_node": "main_hub"}
        ]
    },
    "hall": {
        "title": "任务大殿",
        "text": "大殿里人来人往。告示牌上贴满了各种任务。",
        "choices": [
            {"id": "task_patrol", "text": "A. 接下【巡逻山门】任务（耗时2天，赚10灵石）", "next_node": "main_hub", "effect": {"days_cost": 2, "attr_changes": {"灵石": 10}, "exp_gain": 5}},
            {"id": "back", "text": "B. 转身离开。", "next_node": "main_hub"}
        ]
    },
    "explore_forest": {
        "title": "迷雾森林",
        "text": "你走在林间，四周雾气弥漫。你随时可能遭遇危险，也可能遇到天大的机缘。",
        "choices": [
            {"id": "continue_explore", "text": "A. 继续深入探索（耗时1天）", "next_node": "random_explore", "effect": {"days_cost": 1}},
            {"id": "back_hub", "text": "B. 感觉不对劲，转身回洞府。", "next_node": "main_hub"}
        ]
    },
    "cave_rest": {
        "title": "洞府",
        "text": "你盘腿坐在蒲团上，运转功法，吐纳天地灵气。\n\n经过几天的闭关，你的修为有所精进。",
        "choices": [
            {"id": "c_back", "text": "A. 结束修炼，离开洞府。", "next_node": "main_hub", "effect": {}}
        ]
    },
    "market": {
        "title": "落霞城·坊市",
        "text": "你来到落霞城的坊市。人声鼎沸，各种修炼物资琳琅满目。",
        "choices": [
            {"id": "m_buy1", "text": "A. 购买【聚气丹】（消耗10灵石，增加30修为）", "next_node": "main_hub", "effect": {"attr_changes": {"灵石": -10}, "exp_gain": 30}},
            {"id": "m_back", "text": "B. 离开坊市。", "next_node": "main_hub", "effect": {}}
        ]
    },

    # ================= 突破渡劫（加了特效前置和心魔判定） =================
    # ================= 突破与飞升剧情 =================
    "try_breakthrough": {
        "title": "洞府·渡劫",
        "text": "你感觉体内灵力充盈到了极点，经脉隐隐作痛。突破的契机已到。\n\n但这一次似乎不同，天空中乌云翻滚，劫雷中夹杂着金色的神光——这是飞升上界的通道！",
        "choices": [
            {"id": "do_break", "text": "A. 吞下丹药，引动天雷，强行突破！", "next_node": "breakthrough_success", "effect": {"breakthrough": True}},
            {"id": "wait_break", "text": "B. 再等等，现在心境还不稳。", "next_node": "main_hub"}
        ]
    },
    "breakthrough_success": {
        "title": "天地异象·晋升",
        "text": "轰！\n\n一道粗壮的紫色天雷贯穿云层，直直劈在你的洞府之上。你浑身焦黑，但体内的灵力却如同汪洋大海般汹涌。\n\n你成功了！你跨越了修仙路上的第一道天堑，感受着前所未有的力量。",
        "choices": [
            {"id": "bt_continue", "text": "A. 稳固境界，走出洞府。", "next_node": "main_hub", "effect": {}}
        ]
    },
    "breakthrough_fail": {
        "title": "渡劫失败·重伤",
        "text": "天雷落下，你引以为傲的肉身瞬间被撕裂。\n\n“失败了么……”\n你喷出一口鲜血，修为大跌，经脉寸断。好在你提前准备了护身符，勉强保住了一条命。",
        "choices": [
            {"id": "bf_continue", "text": "A. 吞下丹药，慢慢苟延残喘。", "next_node": "main_hub", "effect": {}}
        ]
    },
    "ascension_choice": {
        "title": "灵界通道·开启",
        "text": "天空中的劫云并未散去，反而裂开了一道巨大的金色裂缝！\n\n无数流光从裂缝中倾泻而下，那是上界的仙气。你被一股不可抗拒的吸力包裹，即将飞升。\n\n通道内雷光闪烁，隐约能看到里面有恐怖的虚空巨兽在游弋。",
        "choices": [
            {"id": "asc_1", "text": "A. 义无反顾地冲入通道，搏一个长生大道！", "next_node": "ascension_event", "effect": {}},
            {"id": "asc_2", "text": "B. 暂时不飞升，先在人间装个逼。", "next_node": "main_hub", "effect": {}}
        ]
    },
    "ascension_event": {
        "title": "飞升通道·虚空巨兽",
        "text": "你在五彩斑斓的空间通道中急速穿梭。突然，一只散发着恐怖气息的虚空巨兽张开了血盆大口，朝你吞噬而来！\n\n你已无退路。",
        "choices": [
            {"id": "asc_fight", "text": "A. 燃烧精血，强行冲破它的阻拦！", "next_node": "ascension_arrive", "effect": {"battle": {"enemy_power": 1000}, "tags": ["飞升先驱"]}},
            {"id": "asc_hide", "text": "B. 收敛气息，藏在通道的壁垒缝隙里等它过去。", "next_node": "ascension_arrive", "condition": {"wisdom_min": 20}, "effect": {"tags": ["隐忍"]}}
        ]
    },
    "ascension_arrive": {
        "title": "灵界·降临",
        "text": "不知过了多久，你重重地摔在一片坚硬的白玉广场上。\n\n你抬起头，被眼前的景象彻底震撼了。\n\n悬浮在云端的巨大宫殿、比山岳还要庞大的远古龙尸、以及空气中浓郁到化不开的仙灵之气。这里，就是你梦寐以求的——灵界！\n\n【第一章 · 凡人逆命 完】",
        "choices": [
            {"id": "end_game", "text": "【感谢游玩】凡人修仙传 第一部 完结（点击返回主菜单）", "next_node": "main_hub", "effect": {"reset": True}}
        ]
    }
}
def get_random_event(event_pool):
    return random.choice(event_pool)

def get_node(node_id):
    if node_id == "cave_rest": return STORY_NODES["cave_rest"]
    if node_id == "market": return STORY_NODES["market"]
    return STORY_NODES.get(node_id, STORY_NODES["main_hub"])
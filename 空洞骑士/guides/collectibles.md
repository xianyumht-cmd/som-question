# 收集品索引（实时状态以 progress/current.json 为准）
 
## 灵丝轴碎片
基础版18块，每2块合成一个完整灵丝轴。当前预计5/18（快照4块，玩家后来明确取得苔栖乡1块）；距离下一次扩容差1块。
 
| ID | 位置 | 状态 | 证据/要求 |
|---|---|---|---|
| spool-mossgrotto | 骸底镇上方苔栖乡隐藏墙 | 已收集 | 玩家确认（快照之后） |
| spool-deep-docks-central | 深坞熔炉之女西南岩浆机关 | 已收集 | 玩家确认；Bone_East_13/Silk Spool=true |
| spool-greymoor | 灰沼气球跑酷 | 已收集 | Greymoor_02/Silk Spool=true |
| spool-bellhart | 钟心镇商人芙蕾 | 已收集 | PurchasedBelltownSpoolSegment=true |
| spool-atla | 阿特拉织巢 | 已收集 | Weave_11/Silk Spool=true |
| spool-slab | 罪石牢狱 The Slab | 待确认 | 需要进入牢狱及蛛攀术；第一幕剩余常规来源 |
| spool-grand-gate | Grand Gate 顶部 | 第二幕待查 | 主线推进 |
| spool-underworks-central | Underworks 中部 | 第二幕待查 | 遭遇战 |
| spool-flea-caravan | 跳蚤旅团奖励 | 第二幕待查 | 12只跳蚤及末代裁决者 |
| spool-whiteward-lift | Whiteward 升降梯底 | 第二幕待查 | White Key |
| spool-cogwork-core | Cogwork Core 下层东南 | 第二幕待查 | 探索 |
| spool-underworks-east | Underworks 东南 | 第二幕待查 | 隐藏墙 |
| spool-sherma | Sherma 支线奖励 | 第二幕待查 | White Key 及支线 |
| spool-jubilana | Jubilana 商人 | 第二幕待查 | 失踪商人任务 |
| spool-deep-docks-east | 深坞东南隐藏区域 | 暂缓 | 钩索与蛛攀术 |
| spool-high-halls | High Halls 高处 | 暂缓 | 二段跳和钩索 |
| spool-memorium | Memorium 西部 | 暂缓 | 二段跳和钩索 |
| spool-grindle | Grindle 商人 | 暂缓 | 二段跳及蛛攀术 |
 
地点和前置依据：https://hollowknight.wiki/w/Spool_Fragment （版本变化时复核）。
 
## 面甲残片
快照 maxHealth=6、heartPieces=2；累计6块（按基础5血和4块/次推算），还需2块到7血。常规第一幕6个来源已全部取得，禁止再次推荐以下地点：
 
| ID | 位置 | 存档证据 |
|---|---|---|
| mask-pebb | 骸底镇商人 | PurchasedBonebottomHeartPiece=true |
| mask-docks | 深坞飞虫遭遇战 | Dock_08/Heart Piece=true |
| mask-far-fields | 远野 | Bone_East_20/Heart Piece=true |
| mask-wormways | 虫道 | Crawl_02/Heart Piece=true |
| mask-shellwood | 甲木林 | Shellwood_14/Heart Piece=true |
| mask-atla | 阿特拉织巢 | Weave_05b/Heart Piece=true |
 
其他面甲来源待第二幕再逐项核验，不因已访问地图推定拾取。参考：https://hollowsilk.gg/silksong/mask-shards/ 。
 
## 制造金属
仓库快照 Tool Metal=0。骸底镇商人购买标记=true；Bone_07 拾取=true；爆燃囊玩家确认已制作。完整来源需依据拾取标记、商店标记和公开位置表逐项校对。不能从库存倒推出所有消耗和来源。详见 snapshot 的 inventory、scenes。
 
## 跳蚤
快照6只已救，ID：Bone_06、Dock_16、Bone_East_05、Bone_East_17b、Ant_03、Coral_35。所有已知 true/false 场景标记见 snapshot/player/fleas.json；西侧高塔玩家确认已救但具体场景 ID 暂不对应，先不计入额外数量。
 
## 工具和纹章
快照19个已解锁工具，完整内部ID、余量、装备槽、物品和遗物见 snapshot/player/inventory.json。当前收割者纹章，已有2个回忆挂坠（快照值）；不要将持有量当实时值。爆燃囊已完成。


## 灰沼·鸦虫湖周边补充核查
- 区域地图：存档 HasGreymoorMap=true，已购买；黑色区域表示尚未探索/绘入。到长椅使用羽毛笔更新地图。
- 灵丝风暴：玩家已确认获取。
- 三重镖 Threefold Pin：旧存档19个已解锁工具中没有此工具，标记为待收集。位置：从织者尖塔向右离开，沿念珠串上到最右平台，击败 Tallcraw 后打破其身后的隐藏墙。
- 鸦虫湖跳蚤：旧存档 SavedFlea_Greymoor_15b=false，疑似未救；从三重镖平台向右下滑翔到第二个 Tallcraw 平台，再降到底层击败螨虫并打破笼子。玩家此前确认救出的中途酒馆东侧高塔跳蚤不重复计入此项。
- 灰沼灵丝轴碎片：Greymoor_02/Silk Spool=true，已收集，不重复推荐。
- 灰沼骨卷轴：旧存档 Relics 清单未见 Bone Scroll；位置在中途酒馆东侧秘密水道尽头尸体，属于灰沼其他区域，不在织者尖塔房间。
- 灰沼记忆挂坠：位于 Bellway 西侧，旧存档状态需进一步核实。

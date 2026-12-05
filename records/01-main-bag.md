# 01-主袋对读癸（打架双朝向·连续第二笔·切档相反·乙夹具不动）

- 袋键：`01-main-bag`
- 结论：**PASS**
- 检查：174 通过 / 0 失败

## 现场说明

- 乙夹具快照：{'id': 6, 'device_id': 2, 'seq': 1, 'payload': '乙端夹具-主袋前埋-脊端乙勿动', 'status': '在缓'}
- 抬深轨迹：[7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]；真实写入 23 笔后深度=30

## 断言记录

| 结果 | 断言 | 证据/细节 |
| --- | --- | --- |
| ✅ | 埋脊端乙夹具 → HTTP 200 | status=200 body={'reason': '实测实测可入：深度5相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 1, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度5对硬30)', 'depth': 5, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'sta |
| ✅ | 乙夹具首笔入缓成功（初始深度 5<软20，实测档放行） | {'reason': '实测实测可入：深度5相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 1, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度5对硬30)', 'depth':  |
| ✅ | 乙夹具行落在入缓条（id/seq/状态可核） | 未找到乙夹具行 |
| ✅ | 配置主袋水位与背压 → HTTP 200 | status=200 body={'id': 1, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'truth_source': '水位实测', 'backpressure': '丢弃', 'downsample_n': 3, 'replay_window_sec': 120, 'frozen': '否', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mode': '水位实测', 'listen_truth': '水位实测', 'admit_truth': '水位实测', 'admit_source': '水位实测', 'ingest_source': '水位实测', 'ingest_truth_source': '水位实测', 'truth': '水位实测', 'tru |
| ✅ | 策略页回读软=20/硬=30/上限=40 | soft=20 hard=30 cap=40 |
| ✅ | 策略页回读真源=水位实测 | 水位实测 |
| ✅ | 对读脊拨定投影=高压须挡（页面造打架） → HTTP 200 | status=200 body={'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mode': '水位实测', 'listen_truth': '水位实测', 'admit_truth': '水位实测', 'admit_source': '水位实测', 'ingest_source': '水位实测', 'ingest_truth_source': '水位实测', 'truth': '水位实测', 'truth_mode': '水位实测', 'source': '水位实测', 'listen_source': '水位实测', 'listen_mode': '水位实测', 'truth_source_short': '实测', 'truth_source_label': '水位实测（听实测）' |
| ✅ | 拨档后投影结论=高压须挡且 pinned | {"conclusion": "挡", "phrase": "高压须挡", "block": true, "pinned": true, "basis": "手拨标定", "depth": 6, "hard_water": 30} |
| ✅ | 现场为真打架 conflict=true（投影挡 vs 实测放） | conflict=True |
| ✅ | 实测侧判 实测可入 / 深度已回软水位之下 | {"conclusion": "放", "phrase": "实测可入", "block": false, "state": "深度已回软水位之下", "reason": "实测深度6<20软水位，必须放行，不得挡", "depth": 6, "soft_water": 20, "hard_water": 30, "over_soft": false, "over_hard": false} |
| ✅ | 同刷投影原文含「深度=6/40」 | 深度=6/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=高压须挡[手拨标定];实测裁决=实测可入[深度已回软水位之下];打架=是;最近对读回执=第1笔/实测侧/通过/态=在缓/深度5->6;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0 |
| ✅ | 同刷投影原文含「软=20」 | 深度=6/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=高压须挡[手拨标定];实测裁决=实测可入[深度已回软水位之下];打架=是;最近对读回执=第1笔/实测侧/通过/态=在缓/深度5->6;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0 |
| ✅ | 同刷投影原文含「硬=30」 | 深度=6/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=高压须挡[手拨标定];实测裁决=实测可入[深度已回软水位之下];打架=是;最近对读回执=第1笔/实测侧/通过/态=在缓/深度5->6;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0 |
| ✅ | 同刷投影原文含「真源听法=水位实测(实测)」 | 深度=6/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=高压须挡[手拨标定];实测裁决=实测可入[深度已回软水位之下];打架=是;最近对读回执=第1笔/实测侧/通过/态=在缓/深度5->6;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0 |
| ✅ | 同刷投影原文含「投影裁决=高压须挡[手拨标定]」 | 深度=6/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=高压须挡[手拨标定];实测裁决=实测可入[深度已回软水位之下];打架=是;最近对读回执=第1笔/实测侧/通过/态=在缓/深度5->6;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0 |
| ✅ | 同刷投影原文含「实测裁决=实测可入[深度已回软水位之下]」 | 深度=6/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=高压须挡[手拨标定];实测裁决=实测可入[深度已回软水位之下];打架=是;最近对读回执=第1笔/实测侧/通过/态=在缓/深度5->6;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0 |
| ✅ | 同刷投影原文含「打架=是」 | 深度=6/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=高压须挡[手拨标定];实测裁决=实测可入[深度已回软水位之下];打架=是;最近对读回执=第1笔/实测侧/通过/态=在缓/深度5->6;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0 |
| ✅ | 同刷 bundle 含 last_truth_verdict 键 | ['projection', 'watermark', 'truth', 'last_truth_verdict'] |
| ✅ | 主袋切档→策略投影 → HTTP 200 | status=200 body={'truth_source': '策略投影', 'truth_source_mode': '策略投影', 'truth_listen': '策略投影', 'truth_listen_mode': '策略投影', 'listen_truth': '策略投影', 'admit_truth': '策略投影', 'admit_source': '策略投影', 'ingest_source': '策略投影', 'ingest_truth_source': '策略投影', 'truth': '策略投影', 'truth_mode': '策略投影', 'source': '策略投影', 'listen_source': '策略投影', 'listen_mode': '策略投影', 'truth_source_short': '投影', 'truth_source_label': '策略投影（听投影）' |
| ✅ | 切换接口回读真源=策略投影 | 策略投影 |
| ✅ | 主袋对读癸 第1笔（投影档·打架） → HTTP 200 | status=200 body={'reason': '投影高压须挡：入缓真源=策略投影，本笔按投影挡（实测实测可入不得翻案）', 'seq': 6, 'ok': False, 'status': '投影拦截', 'truth_source': '策略投影', 'truth_source_short': '投影', 'truth_governing': 'projection', 'projection_verdict': {'conclusion': '挡', 'phrase': '高压须挡', 'block': True, 'pinned': True, 'basis': '手拨标定', 'depth': 6, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深 |
| ✅ | 回执 ok 与预期一致 | got ok=False status=投影拦截 |
| ✅ | 回执状态=投影拦截 | got 投影拦截 |
| ✅ | 回执真源档=策略投影 | got 策略投影 |
| ✅ | 回执带 truth_verdict_id 留痕 | got 2 |
| ✅ | 回执投影结论=高压须挡 | got 高压须挡 |
| ✅ | 回执实测结论=实测可入 | got 实测可入 |
| ✅ | 回执打架标记与现场一致 | got conflict=True |
| ✅ | 回执深度前后值正确 | got 6->6, expect 6->6 |
| ✅ | 对读脊最近回执=主袋第1笔且为挡住 | last={"id": 2, "device_id": 1, "seq": 6, "payload": "主袋对读癸-甲-第1笔", "truth_source": "策略投影", "proj_conclusion": "高压须挡", "proj_block": 1, "measured_conclusion": "实测可入", "measured_block": 0, "conflict": 1, "chosen": "投影", "ok": 0, "status": "投影拦截", "depth_before": 6, "depth_after": 6, "at": "2026-12-05T00:52 |
| ✅ | 被挡后水位读实测深度仍为 6（未写入） | depth=6 |
| ✅ | 被挡笔不写 buffer_rows | 入缓条出现了被挡载荷 |
| ✅ | 主袋对读癸 第2笔（连续·同档） → HTTP 200 | status=200 body={'reason': '投影高压须挡：入缓真源=策略投影，本笔按投影挡（实测实测可入不得翻案）', 'seq': 6, 'ok': False, 'status': '投影拦截', 'truth_source': '策略投影', 'truth_source_short': '投影', 'truth_governing': 'projection', 'projection_verdict': {'conclusion': '挡', 'phrase': '高压须挡', 'block': True, 'pinned': True, 'basis': '手拨标定', 'depth': 6, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深 |
| ✅ | 回执 ok 与预期一致 | got ok=False status=投影拦截 |
| ✅ | 回执状态=投影拦截 | got 投影拦截 |
| ✅ | 回执真源档=策略投影 | got 策略投影 |
| ✅ | 回执带 truth_verdict_id 留痕 | got 3 |
| ✅ | 回执投影结论=高压须挡 | got 高压须挡 |
| ✅ | 回执实测结论=实测可入 | got 实测可入 |
| ✅ | 回执打架标记与现场一致 | got conflict=True |
| ✅ | 回执深度前后值正确 | got 6->6, expect 6->6 |
| ✅ | 两笔回执台账 id 不同（各留痕） | 2 vs 3 |
| ✅ | 回执台账前两条依次为第2笔/第1笔 | [["主袋对读癸-甲-第2笔", 3], ["主袋对读癸-甲-第1笔", 2]] |
| ✅ | 台账行 主袋对读癸-甲-第2笔：挡/投影档/打架 | {"id": 3, "device_id": 1, "seq": 6, "payload": "主袋对读癸-甲-第2笔", "truth_source": "策略投影", "proj_conclusion": "高压须挡", "proj_block": 1, "measured_conclusion": "实测可入", "measured_block": 0, "conflict": 1, "chosen": "投影", "ok": 0, "status": "投影拦截", "depth_before": 6, "depth_after": 6, "at": "2026-12-05T00:52 |
| ✅ | 台账行 主袋对读癸-甲-第1笔：挡/投影档/打架 | {"id": 2, "device_id": 1, "seq": 6, "payload": "主袋对读癸-甲-第1笔", "truth_source": "策略投影", "proj_conclusion": "高压须挡", "proj_block": 1, "measured_conclusion": "实测可入", "measured_block": 0, "conflict": 1, "chosen": "投影", "ok": 0, "status": "投影拦截", "depth_before": 6, "depth_after": 6, "at": "2026-12-05T00:52 |
| ✅ | 同场打架切档→水位实测 → HTTP 200 | status=200 body={'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mode': '水位实测', 'listen_truth': '水位实测', 'admit_truth': '水位实测', 'admit_source': '水位实测', 'ingest_source': '水位实测', 'ingest_truth_source': '水位实测', 'truth': '水位实测', 'truth_mode': '水位实测', 'source': '水位实测', 'listen_source': '水位实测', 'listen_mode': '水位实测', 'truth_source_short': '实测', 'truth_source_label': '水位实测（听实测）' |
| ✅ | 切档后两侧结论原封不动（只是真源档换了） | {"depth": 6, "conflict": true} |
| ✅ | 同场打架·实测档下一笔（必须与投影档相反→通过） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度6相对软20/硬30可核为可入（投影=高压须挡不翻案）', 'seq': 6, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '挡', 'phrase': '高压须挡', 'block': True, 'pinned': True, 'basis': '手拨标定', 'depth': 6, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深度已回软 |
| ✅ | 回执 ok 与预期一致 | got ok=True status=在缓 |
| ✅ | 回执状态=在缓 | got 在缓 |
| ✅ | 回执真源档=水位实测 | got 水位实测 |
| ✅ | 回执带 truth_verdict_id 留痕 | got 4 |
| ✅ | 回执投影结论=高压须挡 | got 高压须挡 |
| ✅ | 回执实测结论=实测可入 | got 实测可入 |
| ✅ | 回执打架标记与现场一致 | got conflict=True |
| ✅ | 回执深度前后值正确 | got 6->7, expect 6->7 |
| ✅ | 拨回策略投影 → HTTP 200 | status=200 body={'truth_source': '策略投影', 'truth_source_mode': '策略投影', 'truth_listen': '策略投影', 'truth_listen_mode': '策略投影', 'listen_truth': '策略投影', 'admit_truth': '策略投影', 'admit_source': '策略投影', 'ingest_source': '策略投影', 'ingest_truth_source': '策略投影', 'truth': '策略投影', 'truth_mode': '策略投影', 'source': '策略投影', 'listen_source': '策略投影', 'listen_mode': '策略投影', 'truth_source_short': '投影', 'truth_source_label': '策略投影（听投影）' |
| ✅ | 拨回投影后对读癸（必须重新挡住） → HTTP 200 | status=200 body={'reason': '投影高压须挡：入缓真源=策略投影，本笔按投影挡（实测实测可入不得翻案）', 'seq': 7, 'ok': False, 'status': '投影拦截', 'truth_source': '策略投影', 'truth_source_short': '投影', 'truth_governing': 'projection', 'projection_verdict': {'conclusion': '挡', 'phrase': '高压须挡', 'block': True, 'pinned': True, 'basis': '手拨标定', 'depth': 7, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深 |
| ✅ | 回执 ok 与预期一致 | got ok=False status=投影拦截 |
| ✅ | 回执状态=投影拦截 | got 投影拦截 |
| ✅ | 回执真源档=策略投影 | got 策略投影 |
| ✅ | 回执带 truth_verdict_id 留痕 | got 5 |
| ✅ | 回执投影结论=高压须挡 | got 高压须挡 |
| ✅ | 回执实测结论=实测可入 | got 实测可入 |
| ✅ | 回执打架标记与现场一致 | got conflict=True |
| ✅ | 回执深度前后值正确 | got 7->7, expect 7->7 |
| ✅ | 投影改拨宽松可入（构造反向打架） → HTTP 200 | status=200 body={'truth_source': '策略投影', 'truth_source_mode': '策略投影', 'truth_listen': '策略投影', 'truth_listen_mode': '策略投影', 'listen_truth': '策略投影', 'admit_truth': '策略投影', 'admit_source': '策略投影', 'ingest_source': '策略投影', 'ingest_truth_source': '策略投影', 'truth': '策略投影', 'truth_mode': '策略投影', 'source': '策略投影', 'listen_source': '策略投影', 'listen_mode': '策略投影', 'truth_source_short': '投影', 'truth_source_label': '策略投影（听投影）' |
| ✅ | 抬深前先置实测档（真实写入才涨深度） → HTTP 200 | status=200 body={'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mode': '水位实测', 'listen_truth': '水位实测', 'admit_truth': '水位实测', 'admit_source': '水位实测', 'ingest_source': '水位实测', 'ingest_truth_source': '水位实测', 'truth': '水位实测', 'truth_mode': '水位实测', 'source': '水位实测', 'listen_source': '水位实测', 'listen_mode': '水位实测', 'truth_source_short': '实测', 'truth_source_label': '水位实测（听实测）' |
| ✅ | 抬深循环#0 水位读 200 | {'depth': 7, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #1（d=7<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度7相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 7, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 7, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深度已回 |
| ✅ | 抬深写入 #1 被实测档放行 | resp={"reason": "实测实测可入：深度7相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 7, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 7, "hard_w |
| ✅ | 抬深循环#1 水位读 200 | {'depth': 8, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #2（d=8<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度8相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 8, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 8, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深度已回 |
| ✅ | 抬深写入 #2 被实测档放行 | resp={"reason": "实测实测可入：深度8相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 8, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 8, "hard_w |
| ✅ | 抬深循环#2 水位读 200 | {'depth': 9, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #3（d=9<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度9相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 9, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 9, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深度已回 |
| ✅ | 抬深写入 #3 被实测档放行 | resp={"reason": "实测实测可入：深度9相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 9, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 9, "hard_w |
| ✅ | 抬深循环#3 水位读 200 | {'depth': 10, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #4（d=10<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度10相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 10, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 10, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深 |
| ✅ | 抬深写入 #4 被实测档放行 | resp={"reason": "实测实测可入：深度10相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 10, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 10, "har |
| ✅ | 抬深循环#4 水位读 200 | {'depth': 11, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #5（d=11<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度11相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 11, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 11, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深 |
| ✅ | 抬深写入 #5 被实测档放行 | resp={"reason": "实测实测可入：深度11相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 11, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 11, "har |
| ✅ | 抬深循环#5 水位读 200 | {'depth': 12, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #6（d=12<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度12相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 12, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 12, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深 |
| ✅ | 抬深写入 #6 被实测档放行 | resp={"reason": "实测实测可入：深度12相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 12, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 12, "har |
| ✅ | 抬深循环#6 水位读 200 | {'depth': 13, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #7（d=13<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度13相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 13, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 13, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深 |
| ✅ | 抬深写入 #7 被实测档放行 | resp={"reason": "实测实测可入：深度13相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 13, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 13, "har |
| ✅ | 抬深循环#7 水位读 200 | {'depth': 14, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #8（d=14<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度14相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 14, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 14, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深 |
| ✅ | 抬深写入 #8 被实测档放行 | resp={"reason": "实测实测可入：深度14相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 14, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 14, "har |
| ✅ | 抬深循环#8 水位读 200 | {'depth': 15, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #9（d=15<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度15相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 15, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 15, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深 |
| ✅ | 抬深写入 #9 被实测档放行 | resp={"reason": "实测实测可入：深度15相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 15, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 15, "har |
| ✅ | 抬深循环#9 水位读 200 | {'depth': 16, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #10（d=16<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度16相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 16, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 16, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深 |
| ✅ | 抬深写入 #10 被实测档放行 | resp={"reason": "实测实测可入：深度16相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 16, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 16, "har |
| ✅ | 抬深循环#10 水位读 200 | {'depth': 17, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #11（d=17<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度17相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 17, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 17, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深 |
| ✅ | 抬深写入 #11 被实测档放行 | resp={"reason": "实测实测可入：深度17相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 17, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 17, "har |
| ✅ | 抬深循环#11 水位读 200 | {'depth': 18, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #12（d=18<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度18相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 18, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 18, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深 |
| ✅ | 抬深写入 #12 被实测档放行 | resp={"reason": "实测实测可入：深度18相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 18, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 18, "har |
| ✅ | 抬深循环#12 水位读 200 | {'depth': 19, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #13（d=19<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度19相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 19, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 19, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '深 |
| ✅ | 抬深写入 #13 被实测档放行 | resp={"reason": "实测实测可入：深度19相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 19, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 19, "har |
| ✅ | 抬深循环#13 水位读 200 | {'depth': 20, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #14（d=20<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度20相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 20, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 20, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '过 |
| ✅ | 抬深写入 #14 被实测档放行 | resp={"reason": "实测实测可入：深度20相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 20, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 20, "har |
| ✅ | 抬深循环#14 水位读 200 | {'depth': 21, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #15（d=21<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度21相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 21, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 21, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '过 |
| ✅ | 抬深写入 #15 被实测档放行 | resp={"reason": "实测实测可入：深度21相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 21, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 21, "har |
| ✅ | 抬深循环#15 水位读 200 | {'depth': 22, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #16（d=22<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度22相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 22, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 22, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '过 |
| ✅ | 抬深写入 #16 被实测档放行 | resp={"reason": "实测实测可入：深度22相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 22, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 22, "har |
| ✅ | 抬深循环#16 水位读 200 | {'depth': 23, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #17（d=23<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度23相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 23, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 23, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '过 |
| ✅ | 抬深写入 #17 被实测档放行 | resp={"reason": "实测实测可入：深度23相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 23, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 23, "har |
| ✅ | 抬深循环#17 水位读 200 | {'depth': 24, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #18（d=24<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度24相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 24, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 24, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '过 |
| ✅ | 抬深写入 #18 被实测档放行 | resp={"reason": "实测实测可入：深度24相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 24, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 24, "har |
| ✅ | 抬深循环#18 水位读 200 | {'depth': 25, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #19（d=25<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度25相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 25, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 25, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '过 |
| ✅ | 抬深写入 #19 被实测档放行 | resp={"reason": "实测实测可入：深度25相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 25, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 25, "har |
| ✅ | 抬深循环#19 水位读 200 | {'depth': 26, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #20（d=26<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度26相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 26, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 26, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '过 |
| ✅ | 抬深写入 #20 被实测档放行 | resp={"reason": "实测实测可入：深度26相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 26, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 26, "har |
| ✅ | 抬深循环#20 水位读 200 | {'depth': 27, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #21（d=27<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度27相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 27, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 27, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '过 |
| ✅ | 抬深写入 #21 被实测档放行 | resp={"reason": "实测实测可入：深度27相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 27, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 27, "har |
| ✅ | 抬深循环#21 水位读 200 | {'depth': 28, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #22（d=28<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度28相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 28, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 28, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '过 |
| ✅ | 抬深写入 #22 被实测档放行 | resp={"reason": "实测实测可入：深度28相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 28, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 28, "har |
| ✅ | 抬深循环#22 水位读 200 | {'depth': 29, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #23（d=29<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度29相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 29, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 29, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'state': '过 |
| ✅ | 抬深写入 #23 被实测档放行 | resp={"reason": "实测实测可入：深度29相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 29, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 29, "har |
| ✅ | 抬深循环#23 水位读 200 | {'depth': 30, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': True, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mod |
| ✅ | 抬深后深度恰在硬水位 30（深度由真实入缓写入改变） | depth=30 writes=23 traj=[7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30] |
| ✅ | 反向打架现场：实测=实测须挡/深度已过硬 | {"conclusion": "挡", "phrase": "实测须挡", "block": true, "state": "深度已过硬水位", "reason": "实测深度30>=30硬水位，必须挡", "depth": 30, "soft_water": 20, "hard_water": 30, "over_soft": true, "over_hard": true} |
| ✅ | 反向打架现场：投影=宽松可入（手拨）且 conflict=true | {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": true, "basis": "手拨标定", "depth": 30, "hard_water": 30} |
| ✅ | 反向打架投影原文含「打架=是」与两侧短语 | 深度=30/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=宽松可入[手拨标定];实测裁决=实测须挡[深度已过硬水位];打架=是;最近对读回执=第29笔/实测侧/通过/态=在缓/深度29->30;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0 |
| ✅ | 反向朝向·实测档硬挡笔 → HTTP 200 | status=200 body={'reason': '硬水位丢弃（入缓真源=水位实测）', 'seq': 30, 'ok': False, 'status': '丢弃', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 30, 'hard_water': 30}, 'measured_verdict': {'conclusion': '挡', 'phrase': '实测须挡', 'block': True, 'state': '深度已过硬水位', 'reason': '实 |
| ✅ | 回执 ok 与预期一致 | got ok=False status=丢弃 |
| ✅ | 回执状态=丢弃 | got 丢弃 |
| ✅ | 回执真源档=水位实测 | got 水位实测 |
| ✅ | 回执带 truth_verdict_id 留痕 | got 29 |
| ✅ | 回执投影结论=宽松可入 | got 宽松可入 |
| ✅ | 回执实测结论=实测须挡 | got 实测须挡 |
| ✅ | 回执打架标记与现场一致 | got conflict=True |
| ✅ | 回执深度前后值正确 | got 30->30, expect 30->30 |
| ✅ | 反向朝向切→投影档 → HTTP 200 | status=200 body={'truth_source': '策略投影', 'truth_source_mode': '策略投影', 'truth_listen': '策略投影', 'truth_listen_mode': '策略投影', 'listen_truth': '策略投影', 'admit_truth': '策略投影', 'admit_source': '策略投影', 'ingest_source': '策略投影', 'ingest_truth_source': '策略投影', 'truth': '策略投影', 'truth_mode': '策略投影', 'source': '策略投影', 'listen_source': '策略投影', 'listen_mode': '策略投影', 'truth_source_short': '投影', 'truth_source_label': '策略投影（听投影）' |
| ✅ | 反向朝向·投影档放行笔（硬上也放） → HTTP 200 | status=200 body={'reason': '投影宽松可入：入缓真源=策略投影，本笔按投影入缓（实测实测须挡不单独改判）', 'seq': 30, 'ok': True, 'status': '在缓', 'truth_source': '策略投影', 'truth_source_short': '投影', 'truth_governing': 'projection', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 30, 'hard_water': 30}, 'measured_verdict': {'conclusion': '挡', 'phrase': '实测须挡', 'block': True, 'state': ' |
| ✅ | 回执 ok 与预期一致 | got ok=True status=在缓 |
| ✅ | 回执状态=在缓 | got 在缓 |
| ✅ | 回执真源档=策略投影 | got 策略投影 |
| ✅ | 回执带 truth_verdict_id 留痕 | got 30 |
| ✅ | 回执投影结论=宽松可入 | got 宽松可入 |
| ✅ | 回执实测结论=实测须挡 | got 实测须挡 |
| ✅ | 回执打架标记与现场一致 | got conflict=True |
| ✅ | 回执深度前后值正确 | got 30->31, expect 30->31 |
| ✅ | 反向朝向再回实测档 → HTTP 200 | status=200 body={'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mode': '水位实测', 'listen_truth': '水位实测', 'admit_truth': '水位实测', 'admit_source': '水位实测', 'ingest_source': '水位实测', 'ingest_truth_source': '水位实测', 'truth': '水位实测', 'truth_mode': '水位实测', 'source': '水位实测', 'listen_source': '水位实测', 'listen_mode': '水位实测', 'truth_source_short': '实测', 'truth_source_label': '水位实测（听实测）' |
| ✅ | 反向朝向·实测再挡笔 → HTTP 200 | status=200 body={'reason': '硬水位丢弃（入缓真源=水位实测）', 'seq': 31, 'ok': False, 'status': '丢弃', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 31, 'hard_water': 30}, 'measured_verdict': {'conclusion': '挡', 'phrase': '实测须挡', 'block': True, 'state': '深度已过硬水位', 'reason': '实 |
| ✅ | 回执 ok 与预期一致 | got ok=False status=丢弃 |
| ✅ | 回执状态=丢弃 | got 丢弃 |
| ✅ | 回执真源档=水位实测 | got 水位实测 |
| ✅ | 回执带 truth_verdict_id 留痕 | got 31 |
| ✅ | 回执投影结论=宽松可入 | got 宽松可入 |
| ✅ | 回执实测结论=实测须挡 | got 实测须挡 |
| ✅ | 回执打架标记与现场一致 | got conflict=True |
| ✅ | 回执深度前后值正确 | got 31->31, expect 31->31 |
| ✅ | 脊端乙夹具未被甲这次打架改写（行仍在且字段一致） | snapshot={'id': 6, 'device_id': 2, 'seq': 1, 'payload': '乙端夹具-主袋前埋-脊端乙勿动', 'status': '在缓'} end={'id': 6, 'device_id': 2, 'seq': 1, 'payload': '乙端夹具-主袋前埋-脊端乙勿动', 'status': '在缓'} |
| ✅ | 脊端乙在入缓条中始终只有夹具这一行 | 乙端行数=1 |
| ✅ | 端名册仍有脊端甲/脊端乙两端 | [[1, "脊端甲", "是"], [2, "脊端乙", "是"]] |

## 逐笔 HTTP 报文（请求/响应留痕）

### 1. `POST /入缓条` → HTTP 200（2026-12-05T08:52:43）

请求：
```json
{
  "device_id": 2,
  "payload": "乙端夹具-主袋前埋-脊端乙勿动"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度5相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 1,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": false,
    "basis": "自动投影(深度5对硬30)",
    "depth": 5,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度5<20软水位，必须放行，不得挡",
    "depth": 5,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 5,
  "depth_after": 6,
  "depth": 6,
  "truth_verdict_id": 1
}
```

### 2. `GET /入缓条` → HTTP 200（2026-12-05T08:52:43）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
[
  {
    "id": 6,
    "device_id": 2,
    "seq": 1,
    "payload": "乙端夹具-主袋前埋-脊端乙勿动",
    "status": "在缓",
    "at": "2026-12-05T00:52:43Z",
    "device_name": "脊端乙"
  },
  {
    "id": 5,
    "device_id": 1,
    "seq": 5,
    "payload": "湿45",
    "status": "在缓",
    "at": "2026-12-05T00:52:38Z",
    "device_name": "脊端甲"
  },
  {
    "id": 4,
    "device_id": 1,
    "seq": 4,
    "payload": "温21.4",
    "status": "在缓",
    "at": "2026-12-05T00:52:38Z",
    "device_name": "脊端甲"
  },
  {
    "id": 3,
    "device_id": 1,
    "seq": 3,
    "payload": "湿44",
    "status": "在缓",
    "at": "2026-12-05T00:52:38Z",
    "device_name": "脊端甲"
  },
  {
    "id": 2,
    "device_id": 1,
    "seq": 2,
    "payload": "温21.2",
    "status": "在缓",
    "at": "2026-12-05T00:52:38Z",
    "device_name": "脊端甲"
  },
  {
    "id": 1,
    "device_id": 1,
    "seq": 1,
    "payload": "温21.0",
    "status": "在缓",
    "at": "2026-12-05T00:52:38Z",
    "device_name": "脊端甲"
  }
]
```

### 3. `POST /策略页` → HTTP 200（2026-12-05T08:52:43）

请求：
```json
{
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "truth_source": "水位实测",
  "backpressure": "丢弃",
  "downsample_n": 3,
  "replay_window_sec": 120,
  "frozen": "否"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "id": 1,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "truth_source": "水位实测",
  "backpressure": "丢弃",
  "downsample_n": 3,
  "replay_window_sec": 120,
  "frozen": "否",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "depth": 6,
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": false,
    "basis": "自动投影(深度6对硬30)",
    "depth": 6,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度6<20软水位，必须放行，不得挡",
    "depth": 6,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 6,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": false,
      "basis": "自动投影(深度6对硬30)",
      "depth": 6,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度6<20软水位，必须放行，不得挡",
      "depth": 6,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  }
}
```

### 4. `POST /对读脊/投影裁决` → HTTP 200（2026-12-05T08:52:43）

请求：
```json
{
  "verdict": "高压须挡"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "depth": 6,
  "soft_water": 20,
  "hard_water": 30,
  "buffer_cap": 40,
  "backpressure": "丢弃",
  "projection_verdict": {
    "conclusion": "挡",
    "phrase": "高压须挡",
    "block": true,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 6,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度6<20软水位，必须放行，不得挡",
    "depth": 6,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": true,
  "conflict_desc": "投影报「高压须挡」而实测判「实测可入」，两侧结论相反；本笔入缓只跟当前真源档「水位实测」"
}
```

### 5. `GET /对读脊` → HTTP 200（2026-12-05T08:52:43）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "projection": {
    "id": 8,
    "kind": "综合",
    "projection": "深度=6/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=高压须挡[手拨标定];实测裁决=实测可入[深度已回软水位之下];打架=是;最近对读回执=第1笔/实测侧/通过/态=在缓/深度5->6;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0",
    "proj_verdict": "高压须挡",
    "proj_block": 1,
    "at": "2026-12-05T00:52:43Z"
  },
  "watermark": {
    "id": 1,
    "buffer_cap": 40,
    "soft_water": 20,
    "hard_water": 30,
    "truth_source": "水位实测",
    "backpressure": "丢弃",
    "downsample_n": 3,
    "replay_window_sec": 120,
    "frozen": "否",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 6,
    "projection_verdict": {
      "conclusion": "挡",
      "phrase": "高压须挡",
      "block": true,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 6,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度6<20软水位，必须放行，不得挡",
      "depth": 6,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": true,
    "conflict_desc": "投影报「高压须挡」而实测判「实测可入」，两侧结论相反；本笔入缓只跟当前真源档「水位实测」",
    "truth_state": {
      "truth_source": "水位实测",
      "truth_source_mode": "水位实测",
      "truth_listen": "水位实测",
      "truth_listen_mode": "水位实测",
      "listen_truth": "水位实测",
      "admit_truth": "水位实测",
      "admit_source": "水位实测",
      "ingest_source": "水位实测",
      "ingest_truth_source": "水位实测",
      "truth": "水位实测",
      "truth_mode": "水位实测",
      "source": "水位实测",
      "listen_source": "水位实测",
      "listen_mode": "水位实测",
      "truth_source_short": "实测",
      "truth_source_label": "水位实测（听实测）",
      "truth_governing": "measured",
      "depth": 6,
      "soft_water": 20,
      "hard_water": 30,
      "buffer_cap": 40,
      "backpressure": "丢弃",
      "projection_verdict": {
        "conclusion": "挡",
        "phrase": "高压须挡",
        "block": true,
        "pinned": true,
        "basis": "手拨标定
...[截断，共 4473 字符；完整内容见 duipai-result.json]
```

### 6. `POST /入缓真源` → HTTP 200（2026-12-05T08:52:44）

请求：
```json
{
  "truth_source": "策略投影"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "truth_source": "策略投影",
  "truth_source_mode": "策略投影",
  "truth_listen": "策略投影",
  "truth_listen_mode": "策略投影",
  "listen_truth": "策略投影",
  "admit_truth": "策略投影",
  "admit_source": "策略投影",
  "ingest_source": "策略投影",
  "ingest_truth_source": "策略投影",
  "truth": "策略投影",
  "truth_mode": "策略投影",
  "source": "策略投影",
  "listen_source": "策略投影",
  "listen_mode": "策略投影",
  "truth_source_short": "投影",
  "truth_source_label": "策略投影（听投影）",
  "truth_governing": "projection",
  "depth": 6,
  "soft_water": 20,
  "hard_water": 30,
  "buffer_cap": 40,
  "backpressure": "丢弃",
  "projection_verdict": {
    "conclusion": "挡",
    "phrase": "高压须挡",
    "block": true,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 6,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度6<20软水位，必须放行，不得挡",
    "depth": 6,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": true,
  "conflict_desc": "投影报「高压须挡」而实测判「实测可入」，两侧结论相反；本笔入缓只跟当前真源档「策略投影」"
}
```

### 7. `POST /入缓条` → HTTP 200（2026-12-05T08:52:44）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋对读癸-甲-第1笔"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "投影高压须挡：入缓真源=策略投影，本笔按投影挡（实测实测可入不得翻案）",
  "seq": 6,
  "ok": false,
  "status": "投影拦截",
  "truth_source": "策略投影",
  "truth_source_short": "投影",
  "truth_governing": "projection",
  "projection_verdict": {
    "conclusion": "挡",
    "phrase": "高压须挡",
    "block": true,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 6,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度6<20软水位，必须放行，不得挡",
    "depth": 6,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": true,
  "depth_before": 6,
  "depth_after": 6,
  "depth": 6,
  "truth_verdict_id": 2
}
```

### 8. `GET /对读脊` → HTTP 200（2026-12-05T08:52:44）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "projection": {
    "id": 11,
    "kind": "综合",
    "projection": "深度=6/40;软=20;硬=30;真源听法=策略投影(投影);投影裁决=高压须挡[手拨标定];实测裁决=实测可入[深度已回软水位之下];打架=是;最近对读回执=第6笔/投影侧/挡住/态=投影拦截/深度6->6;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0",
    "proj_verdict": "高压须挡",
    "proj_block": 1,
    "at": "2026-12-05T00:52:44Z"
  },
  "watermark": {
    "id": 1,
    "buffer_cap": 40,
    "soft_water": 20,
    "hard_water": 30,
    "truth_source": "策略投影",
    "backpressure": "丢弃",
    "downsample_n": 3,
    "replay_window_sec": 120,
    "frozen": "否",
    "truth_source_mode": "策略投影",
    "truth_listen": "策略投影",
    "truth_listen_mode": "策略投影",
    "listen_truth": "策略投影",
    "admit_truth": "策略投影",
    "admit_source": "策略投影",
    "ingest_source": "策略投影",
    "ingest_truth_source": "策略投影",
    "truth": "策略投影",
    "truth_mode": "策略投影",
    "source": "策略投影",
    "listen_source": "策略投影",
    "listen_mode": "策略投影",
    "truth_source_short": "投影",
    "truth_source_label": "策略投影（听投影）",
    "truth_governing": "projection",
    "depth": 6,
    "projection_verdict": {
      "conclusion": "挡",
      "phrase": "高压须挡",
      "block": true,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 6,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度6<20软水位，必须放行，不得挡",
      "depth": 6,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": true,
    "conflict_desc": "投影报「高压须挡」而实测判「实测可入」，两侧结论相反；本笔入缓只跟当前真源档「策略投影」",
    "truth_state": {
      "truth_source": "策略投影",
      "truth_source_mode": "策略投影",
      "truth_listen": "策略投影",
      "truth_listen_mode": "策略投影",
      "listen_truth": "策略投影",
      "admit_truth": "策略投影",
      "admit_source": "策略投影",
      "ingest_source": "策略投影",
      "ingest_truth_source": "策略投影",
      "truth": "策略投影",
      "truth_mode": "策略投影",
      "source": "策略投影",
      "listen_source": "策略投影",
      "listen_mode": "策略投影",
      "truth_source_short": "投影",
      "truth_source_label": "策略投影（听投影）",
      "truth_governing": "projection",
      "depth": 6,
      "soft_water": 20,
      "hard_water": 30,
      "buffer_cap": 40,
      "backpressure": "丢弃",
      "projection_verdict": {
        "conclusion": "挡",
        "phrase": "高压须挡",
        "block": true,
        "pinned": true,
        "basis"
...[截断，共 4480 字符；完整内容见 duipai-result.json]
```

### 9. `GET /水位读` → HTTP 200（2026-12-05T08:52:44）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 6,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": false,
  "over_hard": false,
  "truth_source": "策略投影",
  "truth_source_mode": "策略投影",
  "truth_listen": "策略投影",
  "truth_listen_mode": "策略投影",
  "listen_truth": "策略投影",
  "admit_truth": "策略投影",
  "admit_source": "策略投影",
  "ingest_source": "策略投影",
  "ingest_truth_source": "策略投影",
  "truth": "策略投影",
  "truth_mode": "策略投影",
  "source": "策略投影",
  "listen_source": "策略投影",
  "listen_mode": "策略投影",
  "truth_source_short": "投影",
  "truth_source_label": "策略投影（听投影）",
  "truth_governing": "projection",
  "truth_state": {
    "truth_source": "策略投影",
    "truth_source_mode": "策略投影",
    "truth_listen": "策略投影",
    "truth_listen_mode": "策略投影",
    "listen_truth": "策略投影",
    "admit_truth": "策略投影",
    "admit_source": "策略投影",
    "ingest_source": "策略投影",
    "ingest_truth_source": "策略投影",
    "truth": "策略投影",
    "truth_mode": "策略投影",
    "source": "策略投影",
    "listen_source": "策略投影",
    "listen_mode": "策略投影",
    "truth_source_short": "投影",
    "truth_source_label": "策略投影（听投影）",
    "truth_governing": "projection",
    "depth": 6,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "挡",
      "phrase": "高压须挡",
      "block": true,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 6,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度6<20软水位，必须放行，不得挡",
      "depth": 6,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": true,
    "conflict_desc": "投影报「高压须挡」而实测判「实测可入」，两侧结论相反；本笔入缓只跟当前真源档「策略投影」"
  },
  "projection_verdict": {
    "conclusion": "挡",
    "phrase": "高压须挡",
    "block": true,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 6,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度6<20软水位，必须放行，不得挡",
    "depth": 6,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": true,
  "conflict_desc": "投影报「高压须挡」而实测判「实测可入」，两侧结论相反；本笔入缓只跟当前真源档「策略投影」",
  "backpressure": "丢弃"
}
```

### 10. `GET /入缓条` → HTTP 200（2026-12-05T08:52:44）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
[
  {
    "id": 6,
    "device_id": 2,
    "seq": 1,
    "payload": "乙端夹具-主袋前埋-脊端乙勿动",
    "status": "在缓",
    "at": "2026-12-05T00:52:43Z",
    "device_name": "脊端乙"
  },
  {
    "id": 5,
    "device_id": 1,
    "seq": 5,
    "payload": "湿45",
    "status": "在缓",
    "at": "2026-12-05T00:52:38Z",
    "device_name": "脊端甲"
  },
  {
    "id": 4,
    "device_id": 1,
    "seq": 4,
    "payload": "温21.4",
    "status": "在缓",
    "at": "2026-12-05T00:52:38Z",
    "device_name": "脊端甲"
  },
  {
    "id": 3,
    "device_id": 1,
    "seq": 3,
    "payload": "湿44",
    "status": "在缓",
    "at": "2026-12-05T00:52:38Z",
    "device_name": "脊端甲"
  },
  {
    "id": 2,
    "device_id": 1,
    "seq": 2,
    "payload": "温21.2",
    "status": "在缓",
    "at": "2026-12-05T00:52:38Z",
    "device_name": "脊端甲"
  },
  {
    "id": 1,
    "device_id": 1,
    "seq": 1,
    "payload": "温21.0",
    "status": "在缓",
    "at": "2026-12-05T00:52:38Z",
    "device_name": "脊端甲"
  }
]
```

### 11. `POST /入缓条` → HTTP 200（2026-12-05T08:52:44）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋对读癸-甲-第2笔"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "投影高压须挡：入缓真源=策略投影，本笔按投影挡（实测实测可入不得翻案）",
  "seq": 6,
  "ok": false,
  "status": "投影拦截",
  "truth_source": "策略投影",
  "truth_source_short": "投影",
  "truth_governing": "projection",
  "projection_verdict": {
    "conclusion": "挡",
    "phrase": "高压须挡",
    "block": true,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 6,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度6<20软水位，必须放行，不得挡",
    "depth": 6,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": true,
  "depth_before": 6,
  "depth_after": 6,
  "depth": 6,
  "truth_verdict_id": 3
}
```

### 12. `GET /入缓真源/回执` → HTTP 200（2026-12-05T08:52:44）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
[
  {
    "id": 3,
    "device_id": 1,
    "seq": 6,
    "payload": "主袋对读癸-甲-第2笔",
    "truth_source": "策略投影",
    "proj_conclusion": "高压须挡",
    "proj_block": 1,
    "measured_conclusion": "实测可入",
    "measured_block": 0,
    "conflict": 1,
    "chosen": "投影",
    "ok": 0,
    "status": "投影拦截",
    "depth_before": 6,
    "depth_after": 6,
    "at": "2026-12-05T00:52:44Z",
    "device_name": "脊端甲"
  },
  {
    "id": 2,
    "device_id": 1,
    "seq": 6,
    "payload": "主袋对读癸-甲-第1笔",
    "truth_source": "策略投影",
    "proj_conclusion": "高压须挡",
    "proj_block": 1,
    "measured_conclusion": "实测可入",
    "measured_block": 0,
    "conflict": 1,
    "chosen": "投影",
    "ok": 0,
    "status": "投影拦截",
    "depth_before": 6,
    "depth_after": 6,
    "at": "2026-12-05T00:52:44Z",
    "device_name": "脊端甲"
  },
  {
    "id": 1,
    "device_id": 2,
    "seq": 1,
    "payload": "乙端夹具-主袋前埋-脊端乙勿动",
    "truth_source": "水位实测",
    "proj_conclusion": "宽松可入",
    "proj_block": 0,
    "measured_conclusion": "实测可入",
    "measured_block": 0,
    "conflict": 0,
    "chosen": "实测",
    "ok": 1,
    "status": "在缓",
    "depth_before": 5,
    "depth_after": 6,
    "at": "2026-12-05T00:52:43Z",
    "device_name": "脊端乙"
  }
]
```

### 13. `POST /入缓真源` → HTTP 200（2026-12-05T08:52:44）

请求：
```json
{
  "truth_source": "水位实测"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "depth": 6,
  "soft_water": 20,
  "hard_water": 30,
  "buffer_cap": 40,
  "backpressure": "丢弃",
  "projection_verdict": {
    "conclusion": "挡",
    "phrase": "高压须挡",
    "block": true,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 6,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度6<20软水位，必须放行，不得挡",
    "depth": 6,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": true,
  "conflict_desc": "投影报「高压须挡」而实测判「实测可入」，两侧结论相反；本笔入缓只跟当前真源档「水位实测」"
}
```

### 14. `POST /入缓条` → HTTP 200（2026-12-05T08:52:44）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋对读癸-甲-切到实测笔"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度6相对软20/硬30可核为可入（投影=高压须挡不翻案）",
  "seq": 6,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "挡",
    "phrase": "高压须挡",
    "block": true,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 6,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度6<20软水位，必须放行，不得挡",
    "depth": 6,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": true,
  "depth_before": 6,
  "depth_after": 7,
  "depth": 7,
  "truth_verdict_id": 4
}
```

### 15. `POST /入缓真源` → HTTP 200（2026-12-05T08:52:44）

请求：
```json
{
  "truth_source": "策略投影"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "truth_source": "策略投影",
  "truth_source_mode": "策略投影",
  "truth_listen": "策略投影",
  "truth_listen_mode": "策略投影",
  "listen_truth": "策略投影",
  "admit_truth": "策略投影",
  "admit_source": "策略投影",
  "ingest_source": "策略投影",
  "ingest_truth_source": "策略投影",
  "truth": "策略投影",
  "truth_mode": "策略投影",
  "source": "策略投影",
  "listen_source": "策略投影",
  "listen_mode": "策略投影",
  "truth_source_short": "投影",
  "truth_source_label": "策略投影（听投影）",
  "truth_governing": "projection",
  "depth": 7,
  "soft_water": 20,
  "hard_water": 30,
  "buffer_cap": 40,
  "backpressure": "丢弃",
  "projection_verdict": {
    "conclusion": "挡",
    "phrase": "高压须挡",
    "block": true,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 7,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度7<20软水位，必须放行，不得挡",
    "depth": 7,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": true,
  "conflict_desc": "投影报「高压须挡」而实测判「实测可入」，两侧结论相反；本笔入缓只跟当前真源档「策略投影」"
}
```

### 16. `POST /入缓条` → HTTP 200（2026-12-05T08:52:44）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋对读癸-甲-拨回投影笔"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "投影高压须挡：入缓真源=策略投影，本笔按投影挡（实测实测可入不得翻案）",
  "seq": 7,
  "ok": false,
  "status": "投影拦截",
  "truth_source": "策略投影",
  "truth_source_short": "投影",
  "truth_governing": "projection",
  "projection_verdict": {
    "conclusion": "挡",
    "phrase": "高压须挡",
    "block": true,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 7,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度7<20软水位，必须放行，不得挡",
    "depth": 7,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": true,
  "depth_before": 7,
  "depth_after": 7,
  "depth": 7,
  "truth_verdict_id": 5
}
```

### 17. `POST /对读脊/投影裁决` → HTTP 200（2026-12-05T08:52:45）

请求：
```json
{
  "verdict": "宽松可入"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "truth_source": "策略投影",
  "truth_source_mode": "策略投影",
  "truth_listen": "策略投影",
  "truth_listen_mode": "策略投影",
  "listen_truth": "策略投影",
  "admit_truth": "策略投影",
  "admit_source": "策略投影",
  "ingest_source": "策略投影",
  "ingest_truth_source": "策略投影",
  "truth": "策略投影",
  "truth_mode": "策略投影",
  "source": "策略投影",
  "listen_source": "策略投影",
  "listen_mode": "策略投影",
  "truth_source_short": "投影",
  "truth_source_label": "策略投影（听投影）",
  "truth_governing": "projection",
  "depth": 7,
  "soft_water": 20,
  "hard_water": 30,
  "buffer_cap": 40,
  "backpressure": "丢弃",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 7,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度7<20软水位，必须放行，不得挡",
    "depth": 7,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
}
```

### 18. `POST /入缓真源` → HTTP 200（2026-12-05T08:52:45）

请求：
```json
{
  "truth_source": "水位实测"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "depth": 7,
  "soft_water": 20,
  "hard_water": 30,
  "buffer_cap": 40,
  "backpressure": "丢弃",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 7,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度7<20软水位，必须放行，不得挡",
    "depth": 7,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
}
```

### 19. `GET /水位读` → HTTP 200（2026-12-05T08:52:45）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 7,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": false,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 7,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 7,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度7<20软水位，必须放行，不得挡",
      "depth": 7,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 7,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度7<20软水位，必须放行，不得挡",
    "depth": 7,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 20. `POST /入缓条` → HTTP 200（2026-12-05T08:52:45）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-00-深7"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度7相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 7,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 7,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度7<20软水位，必须放行，不得挡",
    "depth": 7,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 7,
  "depth_after": 8,
  "depth": 8,
  "truth_verdict_id": 6
}
```

### 21. `GET /水位读` → HTTP 200（2026-12-05T08:52:45）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 8,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": false,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 8,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 8,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度8<20软水位，必须放行，不得挡",
      "depth": 8,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 8,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度8<20软水位，必须放行，不得挡",
    "depth": 8,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 22. `POST /入缓条` → HTTP 200（2026-12-05T08:52:45）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-01-深8"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度8相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 8,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 8,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度8<20软水位，必须放行，不得挡",
    "depth": 8,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 8,
  "depth_after": 9,
  "depth": 9,
  "truth_verdict_id": 7
}
```

### 23. `GET /水位读` → HTTP 200（2026-12-05T08:52:45）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 9,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": false,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 9,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 9,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度9<20软水位，必须放行，不得挡",
      "depth": 9,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 9,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度9<20软水位，必须放行，不得挡",
    "depth": 9,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 24. `POST /入缓条` → HTTP 200（2026-12-05T08:52:45）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-02-深9"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度9相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 9,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 9,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度9<20软水位，必须放行，不得挡",
    "depth": 9,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 9,
  "depth_after": 10,
  "depth": 10,
  "truth_verdict_id": 8
}
```

### 25. `GET /水位读` → HTTP 200（2026-12-05T08:52:45）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 10,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": false,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 10,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 10,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度10<20软水位，必须放行，不得挡",
      "depth": 10,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 10,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度10<20软水位，必须放行，不得挡",
    "depth": 10,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 26. `POST /入缓条` → HTTP 200（2026-12-05T08:52:45）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-03-深10"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度10相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 10,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 10,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度10<20软水位，必须放行，不得挡",
    "depth": 10,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 10,
  "depth_after": 11,
  "depth": 11,
  "truth_verdict_id": 9
}
```

### 27. `GET /水位读` → HTTP 200（2026-12-05T08:52:45）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 11,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": false,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 11,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 11,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度11<20软水位，必须放行，不得挡",
      "depth": 11,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 11,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度11<20软水位，必须放行，不得挡",
    "depth": 11,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 28. `POST /入缓条` → HTTP 200（2026-12-05T08:52:46）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-04-深11"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度11相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 11,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 11,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度11<20软水位，必须放行，不得挡",
    "depth": 11,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 11,
  "depth_after": 12,
  "depth": 12,
  "truth_verdict_id": 10
}
```

### 29. `GET /水位读` → HTTP 200（2026-12-05T08:52:46）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 12,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": false,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 12,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 12,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度12<20软水位，必须放行，不得挡",
      "depth": 12,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 12,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度12<20软水位，必须放行，不得挡",
    "depth": 12,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 30. `POST /入缓条` → HTTP 200（2026-12-05T08:52:46）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-05-深12"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度12相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 12,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 12,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度12<20软水位，必须放行，不得挡",
    "depth": 12,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 12,
  "depth_after": 13,
  "depth": 13,
  "truth_verdict_id": 11
}
```

### 31. `GET /水位读` → HTTP 200（2026-12-05T08:52:46）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 13,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": false,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 13,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 13,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度13<20软水位，必须放行，不得挡",
      "depth": 13,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 13,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度13<20软水位，必须放行，不得挡",
    "depth": 13,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 32. `POST /入缓条` → HTTP 200（2026-12-05T08:52:46）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-06-深13"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度13相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 13,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 13,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度13<20软水位，必须放行，不得挡",
    "depth": 13,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 13,
  "depth_after": 14,
  "depth": 14,
  "truth_verdict_id": 12
}
```

### 33. `GET /水位读` → HTTP 200（2026-12-05T08:52:46）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 14,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": false,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 14,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 14,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度14<20软水位，必须放行，不得挡",
      "depth": 14,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 14,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度14<20软水位，必须放行，不得挡",
    "depth": 14,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 34. `POST /入缓条` → HTTP 200（2026-12-05T08:52:46）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-07-深14"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度14相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 14,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 14,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度14<20软水位，必须放行，不得挡",
    "depth": 14,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 14,
  "depth_after": 15,
  "depth": 15,
  "truth_verdict_id": 13
}
```

### 35. `GET /水位读` → HTTP 200（2026-12-05T08:52:46）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 15,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": false,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 15,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 15,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度15<20软水位，必须放行，不得挡",
      "depth": 15,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 15,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度15<20软水位，必须放行，不得挡",
    "depth": 15,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 36. `POST /入缓条` → HTTP 200（2026-12-05T08:52:46）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-08-深15"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度15相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 15,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 15,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度15<20软水位，必须放行，不得挡",
    "depth": 15,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 15,
  "depth_after": 16,
  "depth": 16,
  "truth_verdict_id": 14
}
```

### 37. `GET /水位读` → HTTP 200（2026-12-05T08:52:46）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 16,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": false,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 16,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 16,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度16<20软水位，必须放行，不得挡",
      "depth": 16,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 16,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度16<20软水位，必须放行，不得挡",
    "depth": 16,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 38. `POST /入缓条` → HTTP 200（2026-12-05T08:52:46）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-09-深16"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度16相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 16,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 16,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度16<20软水位，必须放行，不得挡",
    "depth": 16,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 16,
  "depth_after": 17,
  "depth": 17,
  "truth_verdict_id": 15
}
```

### 39. `GET /水位读` → HTTP 200（2026-12-05T08:52:46）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 17,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": false,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 17,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 17,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度17<20软水位，必须放行，不得挡",
      "depth": 17,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 17,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度17<20软水位，必须放行，不得挡",
    "depth": 17,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 40. `POST /入缓条` → HTTP 200（2026-12-05T08:52:47）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-10-深17"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度17相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 17,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 17,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度17<20软水位，必须放行，不得挡",
    "depth": 17,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 17,
  "depth_after": 18,
  "depth": 18,
  "truth_verdict_id": 16
}
```

### 41. `GET /水位读` → HTTP 200（2026-12-05T08:52:47）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 18,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": false,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 18,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 18,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度18<20软水位，必须放行，不得挡",
      "depth": 18,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 18,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度18<20软水位，必须放行，不得挡",
    "depth": 18,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 42. `POST /入缓条` → HTTP 200（2026-12-05T08:52:47）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-11-深18"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度18相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 18,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 18,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度18<20软水位，必须放行，不得挡",
    "depth": 18,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 18,
  "depth_after": 19,
  "depth": 19,
  "truth_verdict_id": 17
}
```

### 43. `GET /水位读` → HTTP 200（2026-12-05T08:52:47）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 19,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": false,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 19,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 19,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "深度已回软水位之下",
      "reason": "实测深度19<20软水位，必须放行，不得挡",
      "depth": 19,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": false,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 19,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度19<20软水位，必须放行，不得挡",
    "depth": 19,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 44. `POST /入缓条` → HTTP 200（2026-12-05T08:52:47）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-12-深19"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度19相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 19,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 19,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "深度已回软水位之下",
    "reason": "实测深度19<20软水位，必须放行，不得挡",
    "depth": 19,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": false,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 19,
  "depth_after": 20,
  "depth": 20,
  "truth_verdict_id": 18
}
```

### 45. `GET /水位读` → HTTP 200（2026-12-05T08:52:47）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 20,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": true,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 20,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 20,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "过软未过硬",
      "reason": "实测深度20介于软20/硬30之间，未触硬保护，可入并作软线预警",
      "depth": 20,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": true,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 20,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度20介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 20,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 46. `POST /入缓条` → HTTP 200（2026-12-05T08:52:47）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-13-深20"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度20相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 20,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 20,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度20介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 20,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 20,
  "depth_after": 21,
  "depth": 21,
  "truth_verdict_id": 19
}
```

### 47. `GET /水位读` → HTTP 200（2026-12-05T08:52:47）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 21,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": true,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 21,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 21,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "过软未过硬",
      "reason": "实测深度21介于软20/硬30之间，未触硬保护，可入并作软线预警",
      "depth": 21,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": true,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 21,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度21介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 21,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 48. `POST /入缓条` → HTTP 200（2026-12-05T08:52:47）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-14-深21"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度21相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 21,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 21,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度21介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 21,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 21,
  "depth_after": 22,
  "depth": 22,
  "truth_verdict_id": 20
}
```

### 49. `GET /水位读` → HTTP 200（2026-12-05T08:52:47）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 22,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": true,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 22,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 22,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "过软未过硬",
      "reason": "实测深度22介于软20/硬30之间，未触硬保护，可入并作软线预警",
      "depth": 22,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": true,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 22,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度22介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 22,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 50. `POST /入缓条` → HTTP 200（2026-12-05T08:52:47）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-15-深22"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度22相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 22,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 22,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度22介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 22,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 22,
  "depth_after": 23,
  "depth": 23,
  "truth_verdict_id": 21
}
```

### 51. `GET /水位读` → HTTP 200（2026-12-05T08:52:47）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 23,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": true,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 23,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 23,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "过软未过硬",
      "reason": "实测深度23介于软20/硬30之间，未触硬保护，可入并作软线预警",
      "depth": 23,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": true,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 23,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度23介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 23,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 52. `POST /入缓条` → HTTP 200（2026-12-05T08:52:48）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-16-深23"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度23相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 23,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 23,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度23介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 23,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 23,
  "depth_after": 24,
  "depth": 24,
  "truth_verdict_id": 22
}
```

### 53. `GET /水位读` → HTTP 200（2026-12-05T08:52:48）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 24,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": true,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 24,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 24,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "过软未过硬",
      "reason": "实测深度24介于软20/硬30之间，未触硬保护，可入并作软线预警",
      "depth": 24,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": true,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 24,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度24介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 24,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 54. `POST /入缓条` → HTTP 200（2026-12-05T08:52:48）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-17-深24"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度24相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 24,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 24,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度24介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 24,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 24,
  "depth_after": 25,
  "depth": 25,
  "truth_verdict_id": 23
}
```

### 55. `GET /水位读` → HTTP 200（2026-12-05T08:52:48）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 25,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": true,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 25,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 25,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "过软未过硬",
      "reason": "实测深度25介于软20/硬30之间，未触硬保护，可入并作软线预警",
      "depth": 25,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": true,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 25,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度25介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 25,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 56. `POST /入缓条` → HTTP 200（2026-12-05T08:52:48）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-18-深25"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度25相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 25,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 25,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度25介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 25,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 25,
  "depth_after": 26,
  "depth": 26,
  "truth_verdict_id": 24
}
```

### 57. `GET /水位读` → HTTP 200（2026-12-05T08:52:48）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 26,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": true,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 26,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 26,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "过软未过硬",
      "reason": "实测深度26介于软20/硬30之间，未触硬保护，可入并作软线预警",
      "depth": 26,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": true,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 26,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度26介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 26,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 58. `POST /入缓条` → HTTP 200（2026-12-05T08:52:48）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-19-深26"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度26相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 26,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 26,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度26介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 26,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 26,
  "depth_after": 27,
  "depth": 27,
  "truth_verdict_id": 25
}
```

### 59. `GET /水位读` → HTTP 200（2026-12-05T08:52:48）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 27,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": true,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 27,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 27,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "过软未过硬",
      "reason": "实测深度27介于软20/硬30之间，未触硬保护，可入并作软线预警",
      "depth": 27,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": true,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 27,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度27介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 27,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 60. `POST /入缓条` → HTTP 200（2026-12-05T08:52:48）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-20-深27"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度27相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 27,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 27,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度27介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 27,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 27,
  "depth_after": 28,
  "depth": 28,
  "truth_verdict_id": 26
}
```

### 61. `GET /水位读` → HTTP 200（2026-12-05T08:52:48）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 28,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": true,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 28,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 28,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "过软未过硬",
      "reason": "实测深度28介于软20/硬30之间，未触硬保护，可入并作软线预警",
      "depth": 28,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": true,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 28,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度28介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 28,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 62. `POST /入缓条` → HTTP 200（2026-12-05T08:52:48）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-21-深28"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度28相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 28,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 28,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度28介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 28,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 28,
  "depth_after": 29,
  "depth": 29,
  "truth_verdict_id": 27
}
```

### 63. `GET /水位读` → HTTP 200（2026-12-05T08:52:48）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 29,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": true,
  "over_hard": false,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 29,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 29,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "放",
      "phrase": "实测可入",
      "block": false,
      "state": "过软未过硬",
      "reason": "实测深度29介于软20/硬30之间，未触硬保护，可入并作软线预警",
      "depth": 29,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": true,
      "over_hard": false
    },
    "conflict": false,
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 29,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度29介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 29,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致",
  "backpressure": "丢弃"
}
```

### 64. `POST /入缓条` → HTTP 200（2026-12-05T08:52:49）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-抬深-22-深29"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度29相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 29,
  "ok": true,
  "status": "在缓",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 29,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "放",
    "phrase": "实测可入",
    "block": false,
    "state": "过软未过硬",
    "reason": "实测深度29介于软20/硬30之间，未触硬保护，可入并作软线预警",
    "depth": 29,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": false
  },
  "conflict": false,
  "depth_before": 29,
  "depth_after": 30,
  "depth": 30,
  "truth_verdict_id": 28
}
```

### 65. `GET /水位读` → HTTP 200（2026-12-05T08:52:49）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 30,
  "buffer_cap": 40,
  "soft_water": 20,
  "hard_water": 30,
  "over_soft": true,
  "over_hard": true,
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "truth_state": {
    "truth_source": "水位实测",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 30,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 30,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "挡",
      "phrase": "实测须挡",
      "block": true,
      "state": "深度已过硬水位",
      "reason": "实测深度30>=30硬水位，必须挡",
      "depth": 30,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": true,
      "over_hard": true
    },
    "conflict": true,
    "conflict_desc": "投影报「宽松可入」而实测判「实测须挡」，两侧结论相反；本笔入缓只跟当前真源档「水位实测」"
  },
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 30,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "挡",
    "phrase": "实测须挡",
    "block": true,
    "state": "深度已过硬水位",
    "reason": "实测深度30>=30硬水位，必须挡",
    "depth": 30,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": true
  },
  "conflict": true,
  "conflict_desc": "投影报「宽松可入」而实测判「实测须挡」，两侧结论相反；本笔入缓只跟当前真源档「水位实测」",
  "backpressure": "丢弃"
}
```

### 66. `GET /对读脊` → HTTP 200（2026-12-05T08:52:49）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "projection": {
    "id": 42,
    "kind": "综合",
    "projection": "深度=30/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=宽松可入[手拨标定];实测裁决=实测须挡[深度已过硬水位];打架=是;最近对读回执=第29笔/实测侧/通过/态=在缓/深度29->30;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0",
    "proj_verdict": "宽松可入",
    "proj_block": 0,
    "at": "2026-12-05T00:52:49Z"
  },
  "watermark": {
    "id": 1,
    "buffer_cap": 40,
    "soft_water": 20,
    "hard_water": 30,
    "truth_source": "水位实测",
    "backpressure": "丢弃",
    "downsample_n": 3,
    "replay_window_sec": 120,
    "frozen": "否",
    "truth_source_mode": "水位实测",
    "truth_listen": "水位实测",
    "truth_listen_mode": "水位实测",
    "listen_truth": "水位实测",
    "admit_truth": "水位实测",
    "admit_source": "水位实测",
    "ingest_source": "水位实测",
    "ingest_truth_source": "水位实测",
    "truth": "水位实测",
    "truth_mode": "水位实测",
    "source": "水位实测",
    "listen_source": "水位实测",
    "listen_mode": "水位实测",
    "truth_source_short": "实测",
    "truth_source_label": "水位实测（听实测）",
    "truth_governing": "measured",
    "depth": 30,
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 30,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "挡",
      "phrase": "实测须挡",
      "block": true,
      "state": "深度已过硬水位",
      "reason": "实测深度30>=30硬水位，必须挡",
      "depth": 30,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": true,
      "over_hard": true
    },
    "conflict": true,
    "conflict_desc": "投影报「宽松可入」而实测判「实测须挡」，两侧结论相反；本笔入缓只跟当前真源档「水位实测」",
    "truth_state": {
      "truth_source": "水位实测",
      "truth_source_mode": "水位实测",
      "truth_listen": "水位实测",
      "truth_listen_mode": "水位实测",
      "listen_truth": "水位实测",
      "admit_truth": "水位实测",
      "admit_source": "水位实测",
      "ingest_source": "水位实测",
      "ingest_truth_source": "水位实测",
      "truth": "水位实测",
      "truth_mode": "水位实测",
      "source": "水位实测",
      "listen_source": "水位实测",
      "listen_mode": "水位实测",
      "truth_source_short": "实测",
      "truth_source_label": "水位实测（听实测）",
      "truth_governing": "measured",
      "depth": 30,
      "soft_water": 20,
      "hard_water": 30,
      "buffer_cap": 40,
      "backpressure": "丢弃",
      "projection_verdict": {
        "conclusion": "放",
        "phrase": "宽松可入",
        "block": false,
        "pinned": true,
        "basis": "手拨标
...[截断，共 4467 字符；完整内容见 duipai-result.json]
```

### 67. `POST /入缓条` → HTTP 200（2026-12-05T08:52:50）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-甲-实测硬挡笔"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "硬水位丢弃（入缓真源=水位实测）",
  "seq": 30,
  "ok": false,
  "status": "丢弃",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 30,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "挡",
    "phrase": "实测须挡",
    "block": true,
    "state": "深度已过硬水位",
    "reason": "实测深度30>=30硬水位，必须挡",
    "depth": 30,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": true
  },
  "conflict": true,
  "depth_before": 30,
  "depth_after": 30,
  "depth": 30,
  "truth_verdict_id": 29
}
```

### 68. `POST /入缓真源` → HTTP 200（2026-12-05T08:52:50）

请求：
```json
{
  "truth_source": "策略投影"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "truth_source": "策略投影",
  "truth_source_mode": "策略投影",
  "truth_listen": "策略投影",
  "truth_listen_mode": "策略投影",
  "listen_truth": "策略投影",
  "admit_truth": "策略投影",
  "admit_source": "策略投影",
  "ingest_source": "策略投影",
  "ingest_truth_source": "策略投影",
  "truth": "策略投影",
  "truth_mode": "策略投影",
  "source": "策略投影",
  "listen_source": "策略投影",
  "listen_mode": "策略投影",
  "truth_source_short": "投影",
  "truth_source_label": "策略投影（听投影）",
  "truth_governing": "projection",
  "depth": 30,
  "soft_water": 20,
  "hard_water": 30,
  "buffer_cap": 40,
  "backpressure": "丢弃",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 30,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "挡",
    "phrase": "实测须挡",
    "block": true,
    "state": "深度已过硬水位",
    "reason": "实测深度30>=30硬水位，必须挡",
    "depth": 30,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": true
  },
  "conflict": true,
  "conflict_desc": "投影报「宽松可入」而实测判「实测须挡」，两侧结论相反；本笔入缓只跟当前真源档「策略投影」"
}
```

### 69. `POST /入缓条` → HTTP 200（2026-12-05T08:52:50）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-甲-投影放行笔"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "投影宽松可入：入缓真源=策略投影，本笔按投影入缓（实测实测须挡不单独改判）",
  "seq": 30,
  "ok": true,
  "status": "在缓",
  "truth_source": "策略投影",
  "truth_source_short": "投影",
  "truth_governing": "projection",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 30,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "挡",
    "phrase": "实测须挡",
    "block": true,
    "state": "深度已过硬水位",
    "reason": "实测深度30>=30硬水位，必须挡",
    "depth": 30,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": true
  },
  "conflict": true,
  "depth_before": 30,
  "depth_after": 31,
  "depth": 31,
  "truth_verdict_id": 30
}
```

### 70. `POST /入缓真源` → HTTP 200（2026-12-05T08:52:50）

请求：
```json
{
  "truth_source": "水位实测"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "truth_source": "水位实测",
  "truth_source_mode": "水位实测",
  "truth_listen": "水位实测",
  "truth_listen_mode": "水位实测",
  "listen_truth": "水位实测",
  "admit_truth": "水位实测",
  "admit_source": "水位实测",
  "ingest_source": "水位实测",
  "ingest_truth_source": "水位实测",
  "truth": "水位实测",
  "truth_mode": "水位实测",
  "source": "水位实测",
  "listen_source": "水位实测",
  "listen_mode": "水位实测",
  "truth_source_short": "实测",
  "truth_source_label": "水位实测（听实测）",
  "truth_governing": "measured",
  "depth": 31,
  "soft_water": 20,
  "hard_water": 30,
  "buffer_cap": 40,
  "backpressure": "丢弃",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 31,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "挡",
    "phrase": "实测须挡",
    "block": true,
    "state": "深度已过硬水位",
    "reason": "实测深度31>=30硬水位，必须挡",
    "depth": 31,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": true
  },
  "conflict": true,
  "conflict_desc": "投影报「宽松可入」而实测判「实测须挡」，两侧结论相反；本笔入缓只跟当前真源档「水位实测」"
}
```

### 71. `POST /入缓条` → HTTP 200（2026-12-05T08:52:50）

请求：
```json
{
  "device_id": 1,
  "payload": "主袋反向-甲-再回实测挡"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "硬水位丢弃（入缓真源=水位实测）",
  "seq": 31,
  "ok": false,
  "status": "丢弃",
  "truth_source": "水位实测",
  "truth_source_short": "实测",
  "truth_governing": "measured",
  "projection_verdict": {
    "conclusion": "放",
    "phrase": "宽松可入",
    "block": false,
    "pinned": true,
    "basis": "手拨标定",
    "depth": 31,
    "hard_water": 30
  },
  "measured_verdict": {
    "conclusion": "挡",
    "phrase": "实测须挡",
    "block": true,
    "state": "深度已过硬水位",
    "reason": "实测深度31>=30硬水位，必须挡",
    "depth": 31,
    "soft_water": 20,
    "hard_water": 30,
    "over_soft": true,
    "over_hard": true
  },
  "conflict": true,
  "depth_before": 31,
  "depth_after": 31,
  "depth": 31,
  "truth_verdict_id": 31
}
```

### 72. `GET /入缓条` → HTTP 200（2026-12-05T08:52:50）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
[
  {
    "id": 31,
    "device_id": 1,
    "seq": 30,
    "payload": "主袋反向-甲-投影放行笔",
    "status": "在缓",
    "at": "2026-12-05T00:52:50Z",
    "device_name": "脊端甲"
  },
  {
    "id": 30,
    "device_id": 1,
    "seq": 29,
    "payload": "主袋反向-抬深-22-深29",
    "status": "在缓",
    "at": "2026-12-05T00:52:48Z",
    "device_name": "脊端甲"
  },
  {
    "id": 29,
    "device_id": 1,
    "seq": 28,
    "payload": "主袋反向-抬深-21-深28",
    "status": "在缓",
    "at": "2026-12-05T00:52:48Z",
    "device_name": "脊端甲"
  },
  {
    "id": 28,
    "device_id": 1,
    "seq": 27,
    "payload": "主袋反向-抬深-20-深27",
    "status": "在缓",
    "at": "2026-12-05T00:52:48Z",
    "device_name": "脊端甲"
  },
  {
    "id": 27,
    "device_id": 1,
    "seq": 26,
    "payload": "主袋反向-抬深-19-深26",
    "status": "在缓",
    "at": "2026-12-05T00:52:48Z",
    "device_name": "脊端甲"
  },
  {
    "id": 26,
    "device_id": 1,
    "seq": 25,
    "payload": "主袋反向-抬深-18-深25",
    "status": "在缓",
    "at": "2026-12-05T00:52:48Z",
    "device_name": "脊端甲"
  },
  {
    "id": 25,
    "device_id": 1,
    "seq": 24,
    "payload": "主袋反向-抬深-17-深24",
    "status": "在缓",
    "at": "2026-12-05T00:52:48Z",
    "device_name": "脊端甲"
  },
  {
    "id": 24,
    "device_id": 1,
    "seq": 23,
    "payload": "主袋反向-抬深-16-深23",
    "status": "在缓",
    "at": "2026-12-05T00:52:47Z",
    "device_name": "脊端甲"
  },
  {
    "id": 23,
    "device_id": 1,
    "seq": 22,
    "payload": "主袋反向-抬深-15-深22",
    "status": "在缓",
    "at": "2026-12-05T00:52:47Z",
    "device_name": "脊端甲"
  },
  {
    "id": 22,
    "device_id": 1,
    "seq": 21,
    "payload": "主袋反向-抬深-14-深21",
    "status": "在缓",
    "at": "2026-12-05T00:52:47Z",
    "device_name": "脊端甲"
  },
  {
    "id": 21,
    "device_id": 1,
    "seq": 20,
    "payload": "主袋反向-抬深-13-深20",
    "status": "在缓",
    "at": "2026-12-05T00:52:47Z",
    "device_name": "脊端甲"
  },
  {
    "id": 20,
    "device_id": 1,
    "seq": 19,
    "payload": "主袋反向-抬深-12-深19",
    "status": "在缓",
    "at": "2026-12-05T00:52:47Z",
    "device_name": "脊端甲"
  },
  {
    "id": 19,
    "device_id": 1,
    "seq": 18,
    "payload": "主袋反向-抬深-11-深18",
    "status": "在缓",
    "at": "2026-12-05T00:52:47Z",
    "device_name": "脊端甲"
  },
  {
    "id": 18,
    "device_id": 1,
    "seq": 17,
    "payload": "主袋反向-抬深-10-深17",
    "status": "在缓",
    "at": "2026-12-05T00:52:46Z",
    "device_name": "脊端甲"
  },
  {
    "id": 17,
  
...[截断，共 5199 字符；完整内容见 duipai-result.json]
```

### 73. `GET /端名册` → HTTP 200（2026-12-05T08:52:50）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
[
  {
    "id": 1,
    "name": "脊端甲",
    "online": "是",
    "last_seen": "2026-12-05T00:52:38Z"
  },
  {
    "id": 2,
    "name": "脊端乙",
    "online": "是",
    "last_seen": "2026-12-05T00:52:38Z"
  }
]
```

---
生成时间：2026-12-05T08:53:06

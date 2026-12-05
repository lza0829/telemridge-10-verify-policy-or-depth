# 02-齐读10甲（独立袋·两侧一致·两档都不打架）

- 袋键：`02-qidu-10jia`
- 结论：**PASS**
- 检查：120 通过 / 0 失败

## 现场说明

- 齐读抬深轨迹末段：[26, 27, 28, 29, 30]；写入 23 笔 → 深度 30

## 断言记录

| 结果 | 断言 | 证据/细节 |
| --- | --- | --- |
| ✅ | 齐读袋固定水位 → HTTP 200 | status=200 body={'id': 1, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'truth_source': '水位实测', 'backpressure': '丢弃', 'downsample_n': 3, 'replay_window_sec': 120, 'frozen': '否', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mode': '水位实测', 'listen_truth': '水位实测', 'admit_truth': '水位实测', 'admit_source': '水位实测', 'ingest_source': '水位实测', 'ingest_truth_source': '水位实测', 'truth': '水位实测', 'tru |
| ✅ | 齐读袋投影恢复自动（不制造打架） → HTTP 200 | status=200 body={'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mode': '水位实测', 'listen_truth': '水位实测', 'admit_truth': '水位实测', 'admit_source': '水位实测', 'ingest_source': '水位实测', 'ingest_truth_source': '水位实测', 'truth': '水位实测', 'truth_mode': '水位实测', 'source': '水位实测', 'listen_source': '水位实测', 'listen_mode': '水位实测', 'truth_source_short': '实测', 'truth_source_label': '水位实测（听实测）' |
| ✅ | 齐读低深现场两侧一致（均放，conflict=false） | {"depth": 5, "conflict": false} pv=宽松可入 mv=实测可入 |
| ✅ | 齐读·低深·实测档 → HTTP 200 | status=200 body={'reason': '实测实测可入：深度5相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 6, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度5对硬30)', 'depth': 5, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'sta |
| ✅ | 回执 ok 与预期一致 | got ok=True status=在缓 |
| ✅ | 回执状态=在缓 | got 在缓 |
| ✅ | 回执真源档=水位实测 | got 水位实测 |
| ✅ | 回执带 truth_verdict_id 留痕 | got 1 |
| ✅ | 回执投影结论=宽松可入 | got 宽松可入 |
| ✅ | 回执实测结论=实测可入 | got 实测可入 |
| ✅ | 回执打架标记与现场一致 | got conflict=False |
| ✅ | 回执深度前后值正确 | got 5->6, expect 5->6 |
| ✅ | 齐读低深切投影档 → HTTP 200 | status=200 body={'truth_source': '策略投影', 'truth_source_mode': '策略投影', 'truth_listen': '策略投影', 'truth_listen_mode': '策略投影', 'listen_truth': '策略投影', 'admit_truth': '策略投影', 'admit_source': '策略投影', 'ingest_source': '策略投影', 'ingest_truth_source': '策略投影', 'truth': '策略投影', 'truth_mode': '策略投影', 'source': '策略投影', 'listen_source': '策略投影', 'listen_mode': '策略投影', 'truth_source_short': '投影', 'truth_source_label': '策略投影（听投影）' |
| ✅ | 齐读·低深·投影档 → HTTP 200 | status=200 body={'reason': '投影宽松可入：入缓真源=策略投影，本笔按投影入缓（实测实测可入不单独改判）', 'seq': 7, 'ok': True, 'status': '在缓', 'truth_source': '策略投影', 'truth_source_short': '投影', 'truth_governing': 'projection', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度6对硬30)', 'depth': 6, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, ' |
| ✅ | 回执 ok 与预期一致 | got ok=True status=在缓 |
| ✅ | 回执状态=在缓 | got 在缓 |
| ✅ | 回执真源档=策略投影 | got 策略投影 |
| ✅ | 回执带 truth_verdict_id 留痕 | got 2 |
| ✅ | 回执投影结论=宽松可入 | got 宽松可入 |
| ✅ | 回执实测结论=实测可入 | got 实测可入 |
| ✅ | 回执打架标记与现场一致 | got conflict=False |
| ✅ | 回执深度前后值正确 | got 6->7, expect 6->7 |
| ✅ | 齐读抬深置实测档 → HTTP 200 | status=200 body={'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mode': '水位实测', 'listen_truth': '水位实测', 'admit_truth': '水位实测', 'admit_source': '水位实测', 'ingest_source': '水位实测', 'ingest_truth_source': '水位实测', 'truth': '水位实测', 'truth_mode': '水位实测', 'source': '水位实测', 'listen_source': '水位实测', 'listen_mode': '水位实测', 'truth_source_short': '实测', 'truth_source_label': '水位实测（听实测）' |
| ✅ | 抬深循环#0 水位读 200 | {'depth': 7, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #1（d=7<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度7相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 8, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度7对硬30)', 'depth': 7, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'sta |
| ✅ | 抬深写入 #1 被实测档放行 | resp={"reason": "实测实测可入：深度7相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 8, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度7对硬30)", "depth":  |
| ✅ | 抬深循环#1 水位读 200 | {'depth': 8, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #2（d=8<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度8相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 9, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度8对硬30)', 'depth': 8, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'sta |
| ✅ | 抬深写入 #2 被实测档放行 | resp={"reason": "实测实测可入：深度8相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 9, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度8对硬30)", "depth":  |
| ✅ | 抬深循环#2 水位读 200 | {'depth': 9, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #3（d=9<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度9相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 10, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度9对硬30)', 'depth': 9, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False, 'st |
| ✅ | 抬深写入 #3 被实测档放行 | resp={"reason": "实测实测可入：深度9相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 10, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度9对硬30)", "depth": |
| ✅ | 抬深循环#3 水位读 200 | {'depth': 10, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #4（d=10<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度10相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 11, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度10对硬30)', 'depth': 10, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #4 被实测档放行 | resp={"reason": "实测实测可入：深度10相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 11, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度10对硬30)", "depth |
| ✅ | 抬深循环#4 水位读 200 | {'depth': 11, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #5（d=11<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度11相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 12, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度11对硬30)', 'depth': 11, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #5 被实测档放行 | resp={"reason": "实测实测可入：深度11相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 12, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度11对硬30)", "depth |
| ✅ | 抬深循环#5 水位读 200 | {'depth': 12, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #6（d=12<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度12相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 13, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度12对硬30)', 'depth': 12, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #6 被实测档放行 | resp={"reason": "实测实测可入：深度12相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 13, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度12对硬30)", "depth |
| ✅ | 抬深循环#6 水位读 200 | {'depth': 13, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #7（d=13<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度13相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 14, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度13对硬30)', 'depth': 13, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #7 被实测档放行 | resp={"reason": "实测实测可入：深度13相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 14, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度13对硬30)", "depth |
| ✅ | 抬深循环#7 水位读 200 | {'depth': 14, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #8（d=14<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度14相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 15, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度14对硬30)', 'depth': 14, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #8 被实测档放行 | resp={"reason": "实测实测可入：深度14相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 15, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度14对硬30)", "depth |
| ✅ | 抬深循环#8 水位读 200 | {'depth': 15, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #9（d=15<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度15相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 16, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度15对硬30)', 'depth': 15, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #9 被实测档放行 | resp={"reason": "实测实测可入：深度15相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 16, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度15对硬30)", "depth |
| ✅ | 抬深循环#9 水位读 200 | {'depth': 16, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #10（d=16<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度16相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 17, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度16对硬30)', 'depth': 16, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #10 被实测档放行 | resp={"reason": "实测实测可入：深度16相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 17, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度16对硬30)", "depth |
| ✅ | 抬深循环#10 水位读 200 | {'depth': 17, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #11（d=17<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度17相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 18, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度17对硬30)', 'depth': 17, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #11 被实测档放行 | resp={"reason": "实测实测可入：深度17相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 18, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度17对硬30)", "depth |
| ✅ | 抬深循环#11 水位读 200 | {'depth': 18, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #12（d=18<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度18相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 19, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度18对硬30)', 'depth': 18, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #12 被实测档放行 | resp={"reason": "实测实测可入：深度18相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 19, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度18对硬30)", "depth |
| ✅ | 抬深循环#12 水位读 200 | {'depth': 19, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_m |
| ✅ | 抬深写入 #13（d=19<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度19相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 20, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度19对硬30)', 'depth': 19, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #13 被实测档放行 | resp={"reason": "实测实测可入：深度19相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 20, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度19对硬30)", "depth |
| ✅ | 抬深循环#13 水位读 200 | {'depth': 20, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #14（d=20<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度20相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 21, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度20对硬30)', 'depth': 20, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #14 被实测档放行 | resp={"reason": "实测实测可入：深度20相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 21, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度20对硬30)", "depth |
| ✅ | 抬深循环#14 水位读 200 | {'depth': 21, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #15（d=21<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度21相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 22, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度21对硬30)', 'depth': 21, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #15 被实测档放行 | resp={"reason": "实测实测可入：深度21相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 22, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度21对硬30)", "depth |
| ✅ | 抬深循环#15 水位读 200 | {'depth': 22, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #16（d=22<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度22相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 23, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度22对硬30)', 'depth': 22, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #16 被实测档放行 | resp={"reason": "实测实测可入：深度22相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 23, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度22对硬30)", "depth |
| ✅ | 抬深循环#16 水位读 200 | {'depth': 23, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #17（d=23<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度23相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 24, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度23对硬30)', 'depth': 23, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #17 被实测档放行 | resp={"reason": "实测实测可入：深度23相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 24, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度23对硬30)", "depth |
| ✅ | 抬深循环#17 水位读 200 | {'depth': 24, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #18（d=24<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度24相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 25, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度24对硬30)', 'depth': 24, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #18 被实测档放行 | resp={"reason": "实测实测可入：深度24相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 25, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度24对硬30)", "depth |
| ✅ | 抬深循环#18 水位读 200 | {'depth': 25, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #19（d=25<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度25相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 26, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度25对硬30)', 'depth': 25, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #19 被实测档放行 | resp={"reason": "实测实测可入：深度25相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 26, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度25对硬30)", "depth |
| ✅ | 抬深循环#19 水位读 200 | {'depth': 26, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #20（d=26<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度26相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 27, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度26对硬30)', 'depth': 26, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #20 被实测档放行 | resp={"reason": "实测实测可入：深度26相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 27, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度26对硬30)", "depth |
| ✅ | 抬深循环#20 水位读 200 | {'depth': 27, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #21（d=27<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度27相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 28, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度27对硬30)', 'depth': 27, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #21 被实测档放行 | resp={"reason": "实测实测可入：深度27相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 28, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度27对硬30)", "depth |
| ✅ | 抬深循环#21 水位读 200 | {'depth': 28, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #22（d=28<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度28相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 29, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度28对硬30)', 'depth': 28, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #22 被实测档放行 | resp={"reason": "实测实测可入：深度28相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 29, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度28对硬30)", "depth |
| ✅ | 抬深循环#22 水位读 200 | {'depth': 29, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 抬深写入 #23（d=29<硬30，实测档应放行） → HTTP 200 | status=200 body={'reason': '实测实测可入：深度29相对软20/硬30可核为可入（投影=宽松可入不翻案）', 'seq': 30, 'ok': True, 'status': '在缓', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': False, 'basis': '自动投影(深度29对硬30)', 'depth': 29, 'hard_water': 30}, 'measured_verdict': {'conclusion': '放', 'phrase': '实测可入', 'block': False,  |
| ✅ | 抬深写入 #23 被实测档放行 | resp={"reason": "实测实测可入：深度29相对软20/硬30可核为可入（投影=宽松可入不翻案）", "seq": 30, "ok": true, "status": "在缓", "truth_source": "水位实测", "truth_source_short": "实测", "truth_governing": "measured", "projection_verdict": {"conclusion": "放", "phrase": "宽松可入", "block": false, "pinned": false, "basis": "自动投影(深度29对硬30)", "depth |
| ✅ | 抬深循环#23 水位读 200 | {'depth': 30, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': True, 'over_hard': True, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mod |
| ✅ | 齐读抬深到 30 | depth=30 writes=23 |
| ✅ | 齐读高压现场两侧一致（投影自动高压须挡 == 实测须挡，conflict=false） | {"conflict": false, "pv": "高压须挡", "mv": "实测须挡"} |
| ✅ | 齐读投影原文写明 打架=否 | 深度=30/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=高压须挡[自动投影(深度30对硬30)];实测裁决=实测须挡[深度已过硬水位];打架=否;最近对读回执=第30笔/实测侧/通过/态=在缓/深度29->30;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0 |
| ✅ | 齐读·高深·实测档一致挡 → HTTP 200 | status=200 body={'reason': '硬水位丢弃（入缓真源=水位实测）', 'seq': 31, 'ok': False, 'status': '丢弃', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '挡', 'phrase': '高压须挡', 'block': True, 'pinned': False, 'basis': '自动投影(深度30对硬30)', 'depth': 30, 'hard_water': 30}, 'measured_verdict': {'conclusion': '挡', 'phrase': '实测须挡', 'block': True, 'state': '深度已过硬水位', 'r |
| ✅ | 回执 ok 与预期一致 | got ok=False status=丢弃 |
| ✅ | 回执状态=丢弃 | got 丢弃 |
| ✅ | 回执真源档=水位实测 | got 水位实测 |
| ✅ | 回执带 truth_verdict_id 留痕 | got 26 |
| ✅ | 回执投影结论=高压须挡 | got 高压须挡 |
| ✅ | 回执实测结论=实测须挡 | got 实测须挡 |
| ✅ | 回执打架标记与现场一致 | got conflict=False |
| ✅ | 回执深度前后值正确 | got 30->30, expect 30->30 |
| ✅ | 齐读高深切投影档 → HTTP 200 | status=200 body={'truth_source': '策略投影', 'truth_source_mode': '策略投影', 'truth_listen': '策略投影', 'truth_listen_mode': '策略投影', 'listen_truth': '策略投影', 'admit_truth': '策略投影', 'admit_source': '策略投影', 'ingest_source': '策略投影', 'ingest_truth_source': '策略投影', 'truth': '策略投影', 'truth_mode': '策略投影', 'source': '策略投影', 'listen_source': '策略投影', 'listen_mode': '策略投影', 'truth_source_short': '投影', 'truth_source_label': '策略投影（听投影）' |
| ✅ | 齐读·高深·投影档一致挡 → HTTP 200 | status=200 body={'reason': '投影高压须挡：入缓真源=策略投影，本笔按投影挡（实测实测须挡不得翻案）', 'seq': 31, 'ok': False, 'status': '投影拦截', 'truth_source': '策略投影', 'truth_source_short': '投影', 'truth_governing': 'projection', 'projection_verdict': {'conclusion': '挡', 'phrase': '高压须挡', 'block': True, 'pinned': False, 'basis': '自动投影(深度30对硬30)', 'depth': 30, 'hard_water': 30}, 'measured_verdict': {'conclusion': '挡', 'phrase': '实测须挡', 'block': True, |
| ✅ | 回执 ok 与预期一致 | got ok=False status=投影拦截 |
| ✅ | 回执状态=投影拦截 | got 投影拦截 |
| ✅ | 回执真源档=策略投影 | got 策略投影 |
| ✅ | 回执带 truth_verdict_id 留痕 | got 27 |
| ✅ | 回执投影结论=高压须挡 | got 高压须挡 |
| ✅ | 回执实测结论=实测须挡 | got 实测须挡 |
| ✅ | 回执打架标记与现场一致 | got conflict=False |
| ✅ | 回执深度前后值正确 | got 30->30, expect 30->30 |
| ✅ | 齐读袋台账不含主袋/半10/切端任何载荷（独立袋） | payloads=['齐读10甲-高深-投影档一致挡', '齐读10甲-高深-实测档一致挡', '齐读10甲-抬深-22-深29', '齐读10甲-抬深-21-深28', '齐读10甲-抬深-20-深27', '齐读10甲-抬深-19-深26', '齐读10甲-抬深-18-深25', '齐读10甲-抬深-17-深24', '齐读10甲-抬深-16-深23', '齐读10甲-抬深-15-深22', '齐读10甲-抬深-14-深21', '齐读10甲-抬深-13-深20'] |
| ✅ | 齐读四笔留痕且 conflict=0：齐读10甲-低深-实测档一致笔 | {"id": 1, "device_id": 1, "seq": 6, "payload": "齐读10甲-低深-实测档一致笔", "truth_source": "水位实测", "proj_conclusion": "宽松可入", "proj_block": 0, "measured_conclusion": "实测可入", "measured_block": 0, "conflict": 0, "chosen": "实测", "ok": 1, "status": "在缓", "depth_before": 5, |
| ✅ | 齐读四笔留痕且 conflict=0：齐读10甲-低深-投影档一致笔 | {"id": 2, "device_id": 1, "seq": 7, "payload": "齐读10甲-低深-投影档一致笔", "truth_source": "策略投影", "proj_conclusion": "宽松可入", "proj_block": 0, "measured_conclusion": "实测可入", "measured_block": 0, "conflict": 0, "chosen": "投影", "ok": 1, "status": "在缓", "depth_before": 6, |
| ✅ | 齐读四笔留痕且 conflict=0：齐读10甲-高深-实测档一致挡 | {"id": 26, "device_id": 1, "seq": 31, "payload": "齐读10甲-高深-实测档一致挡", "truth_source": "水位实测", "proj_conclusion": "高压须挡", "proj_block": 1, "measured_conclusion": "实测须挡", "measured_block": 1, "conflict": 0, "chosen": "实测", "ok": 0, "status": "丢弃", "depth_before":  |
| ✅ | 齐读四笔留痕且 conflict=0：齐读10甲-高深-投影档一致挡 | {"id": 27, "device_id": 1, "seq": 31, "payload": "齐读10甲-高深-投影档一致挡", "truth_source": "策略投影", "proj_conclusion": "高压须挡", "proj_block": 1, "measured_conclusion": "实测须挡", "measured_block": 1, "conflict": 0, "chosen": "投影", "ok": 0, "status": "投影拦截", "depth_before" |

## 逐笔 HTTP 报文（请求/响应留痕）

### 1. `POST /策略页` → HTTP 200（2026-12-05T08:52:51）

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
  "depth": 5,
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
    "depth": 5,
    "soft_water": 20,
    "hard_water": 30,
    "buffer_cap": 40,
    "backpressure": "丢弃",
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
    "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
  }
}
```

### 2. `POST /对读脊/投影裁决` → HTTP 200（2026-12-05T08:52:51）

请求：
```json
{
  "verdict": "自动"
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
  "depth": 5,
  "soft_water": 20,
  "hard_water": 30,
  "buffer_cap": 40,
  "backpressure": "丢弃",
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
  "conflict_desc": "投影「宽松可入」与实测「实测可入」一致"
}
```

### 3. `POST /入缓条` → HTTP 200（2026-12-05T08:52:51）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-低深-实测档一致笔"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度5相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 6,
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

### 4. `POST /入缓真源` → HTTP 200（2026-12-05T08:52:51）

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
```

### 5. `POST /入缓条` → HTTP 200（2026-12-05T08:52:52）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-低深-投影档一致笔"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "投影宽松可入：入缓真源=策略投影，本笔按投影入缓（实测实测可入不单独改判）",
  "seq": 7,
  "ok": true,
  "status": "在缓",
  "truth_source": "策略投影",
  "truth_source_short": "投影",
  "truth_governing": "projection",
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
  "depth_before": 6,
  "depth_after": 7,
  "depth": 7,
  "truth_verdict_id": 2
}
```

### 6. `POST /入缓真源` → HTTP 200（2026-12-05T08:52:52）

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
    "pinned": false,
    "basis": "自动投影(深度7对硬30)",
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

### 7. `GET /水位读` → HTTP 200（2026-12-05T08:52:52）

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
      "pinned": false,
      "basis": "自动投影(深度7对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度7对硬30)",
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

### 8. `POST /入缓条` → HTTP 200（2026-12-05T08:52:52）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-00-深7"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度7相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度7对硬30)",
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
  "truth_verdict_id": 3
}
```

### 9. `GET /水位读` → HTTP 200（2026-12-05T08:52:52）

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
      "pinned": false,
      "basis": "自动投影(深度8对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度8对硬30)",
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

### 10. `POST /入缓条` → HTTP 200（2026-12-05T08:52:52）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-01-深8"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度8相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度8对硬30)",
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
  "truth_verdict_id": 4
}
```

### 11. `GET /水位读` → HTTP 200（2026-12-05T08:52:52）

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
      "pinned": false,
      "basis": "自动投影(深度9对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度9对硬30)",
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

### 12. `POST /入缓条` → HTTP 200（2026-12-05T08:52:52）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-02-深9"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度9相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度9对硬30)",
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
  "truth_verdict_id": 5
}
```

### 13. `GET /水位读` → HTTP 200（2026-12-05T08:52:52）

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
      "pinned": false,
      "basis": "自动投影(深度10对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度10对硬30)",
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

### 14. `POST /入缓条` → HTTP 200（2026-12-05T08:52:52）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-03-深10"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度10相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度10对硬30)",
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
  "truth_verdict_id": 6
}
```

### 15. `GET /水位读` → HTTP 200（2026-12-05T08:52:52）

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
      "pinned": false,
      "basis": "自动投影(深度11对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度11对硬30)",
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

### 16. `POST /入缓条` → HTTP 200（2026-12-05T08:52:53）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-04-深11"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度11相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度11对硬30)",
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
  "truth_verdict_id": 7
}
```

### 17. `GET /水位读` → HTTP 200（2026-12-05T08:52:53）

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
      "pinned": false,
      "basis": "自动投影(深度12对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度12对硬30)",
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

### 18. `POST /入缓条` → HTTP 200（2026-12-05T08:52:53）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-05-深12"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度12相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度12对硬30)",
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
  "truth_verdict_id": 8
}
```

### 19. `GET /水位读` → HTTP 200（2026-12-05T08:52:53）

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
      "pinned": false,
      "basis": "自动投影(深度13对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度13对硬30)",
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

### 20. `POST /入缓条` → HTTP 200（2026-12-05T08:52:53）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-06-深13"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度13相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度13对硬30)",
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
  "truth_verdict_id": 9
}
```

### 21. `GET /水位读` → HTTP 200（2026-12-05T08:52:53）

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
      "pinned": false,
      "basis": "自动投影(深度14对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度14对硬30)",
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

### 22. `POST /入缓条` → HTTP 200（2026-12-05T08:52:53）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-07-深14"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度14相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度14对硬30)",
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
  "truth_verdict_id": 10
}
```

### 23. `GET /水位读` → HTTP 200（2026-12-05T08:52:53）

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
      "pinned": false,
      "basis": "自动投影(深度15对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度15对硬30)",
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

### 24. `POST /入缓条` → HTTP 200（2026-12-05T08:52:53）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-08-深15"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度15相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度15对硬30)",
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
  "truth_verdict_id": 11
}
```

### 25. `GET /水位读` → HTTP 200（2026-12-05T08:52:53）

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
      "pinned": false,
      "basis": "自动投影(深度16对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度16对硬30)",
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

### 26. `POST /入缓条` → HTTP 200（2026-12-05T08:52:53）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-09-深16"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度16相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度16对硬30)",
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
  "truth_verdict_id": 12
}
```

### 27. `GET /水位读` → HTTP 200（2026-12-05T08:52:53）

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
      "pinned": false,
      "basis": "自动投影(深度17对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度17对硬30)",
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

### 28. `POST /入缓条` → HTTP 200（2026-12-05T08:52:54）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-10-深17"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度17相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度17对硬30)",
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
  "truth_verdict_id": 13
}
```

### 29. `GET /水位读` → HTTP 200（2026-12-05T08:52:54）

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
      "pinned": false,
      "basis": "自动投影(深度18对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度18对硬30)",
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

### 30. `POST /入缓条` → HTTP 200（2026-12-05T08:52:54）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-11-深18"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度18相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度18对硬30)",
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
  "truth_verdict_id": 14
}
```

### 31. `GET /水位读` → HTTP 200（2026-12-05T08:52:54）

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
      "pinned": false,
      "basis": "自动投影(深度19对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度19对硬30)",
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

### 32. `POST /入缓条` → HTTP 200（2026-12-05T08:52:55）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-12-深19"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度19相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度19对硬30)",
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
  "truth_verdict_id": 15
}
```

### 33. `GET /水位读` → HTTP 200（2026-12-05T08:52:55）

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
      "pinned": false,
      "basis": "自动投影(深度20对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度20对硬30)",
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

### 34. `POST /入缓条` → HTTP 200（2026-12-05T08:52:55）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-13-深20"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度20相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度20对硬30)",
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
  "truth_verdict_id": 16
}
```

### 35. `GET /水位读` → HTTP 200（2026-12-05T08:52:55）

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
      "pinned": false,
      "basis": "自动投影(深度21对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度21对硬30)",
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

### 36. `POST /入缓条` → HTTP 200（2026-12-05T08:52:55）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-14-深21"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度21相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度21对硬30)",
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
  "truth_verdict_id": 17
}
```

### 37. `GET /水位读` → HTTP 200（2026-12-05T08:52:55）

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
      "pinned": false,
      "basis": "自动投影(深度22对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度22对硬30)",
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

### 38. `POST /入缓条` → HTTP 200（2026-12-05T08:52:55）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-15-深22"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度22相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度22对硬30)",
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
  "truth_verdict_id": 18
}
```

### 39. `GET /水位读` → HTTP 200（2026-12-05T08:52:55）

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
      "pinned": false,
      "basis": "自动投影(深度23对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度23对硬30)",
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

### 40. `POST /入缓条` → HTTP 200（2026-12-05T08:52:56）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-16-深23"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度23相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度23对硬30)",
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
  "truth_verdict_id": 19
}
```

### 41. `GET /水位读` → HTTP 200（2026-12-05T08:52:56）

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
      "pinned": false,
      "basis": "自动投影(深度24对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度24对硬30)",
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

### 42. `POST /入缓条` → HTTP 200（2026-12-05T08:52:56）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-17-深24"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度24相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度24对硬30)",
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
  "truth_verdict_id": 20
}
```

### 43. `GET /水位读` → HTTP 200（2026-12-05T08:52:56）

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
      "pinned": false,
      "basis": "自动投影(深度25对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度25对硬30)",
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

### 44. `POST /入缓条` → HTTP 200（2026-12-05T08:52:56）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-18-深25"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度25相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度25对硬30)",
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
  "truth_verdict_id": 21
}
```

### 45. `GET /水位读` → HTTP 200（2026-12-05T08:52:56）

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
      "pinned": false,
      "basis": "自动投影(深度26对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度26对硬30)",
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

### 46. `POST /入缓条` → HTTP 200（2026-12-05T08:52:56）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-19-深26"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度26相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度26对硬30)",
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
  "truth_verdict_id": 22
}
```

### 47. `GET /水位读` → HTTP 200（2026-12-05T08:52:56）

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
      "pinned": false,
      "basis": "自动投影(深度27对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度27对硬30)",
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

### 48. `POST /入缓条` → HTTP 200（2026-12-05T08:52:56）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-20-深27"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度27相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度27对硬30)",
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
  "truth_verdict_id": 23
}
```

### 49. `GET /水位读` → HTTP 200（2026-12-05T08:52:56）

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
      "pinned": false,
      "basis": "自动投影(深度28对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度28对硬30)",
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

### 50. `POST /入缓条` → HTTP 200（2026-12-05T08:52:57）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-21-深28"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度28相对软20/硬30可核为可入（投影=宽松可入不翻案）",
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
    "pinned": false,
    "basis": "自动投影(深度28对硬30)",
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
  "truth_verdict_id": 24
}
```

### 51. `GET /水位读` → HTTP 200（2026-12-05T08:52:57）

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
      "pinned": false,
      "basis": "自动投影(深度29对硬30)",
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
    "pinned": false,
    "basis": "自动投影(深度29对硬30)",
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

### 52. `POST /入缓条` → HTTP 200（2026-12-05T08:52:57）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-抬深-22-深29"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "实测实测可入：深度29相对软20/硬30可核为可入（投影=宽松可入不翻案）",
  "seq": 30,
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
    "basis": "自动投影(深度29对硬30)",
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
  "truth_verdict_id": 25
}
```

### 53. `GET /水位读` → HTTP 200（2026-12-05T08:52:57）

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
      "conclusion": "挡",
      "phrase": "高压须挡",
      "block": true,
      "pinned": false,
      "basis": "自动投影(深度30对硬30)",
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
    "conflict": false,
    "conflict_desc": "投影「高压须挡」与实测「实测须挡」一致"
  },
  "projection_verdict": {
    "conclusion": "挡",
    "phrase": "高压须挡",
    "block": true,
    "pinned": false,
    "basis": "自动投影(深度30对硬30)",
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
  "conflict": false,
  "conflict_desc": "投影「高压须挡」与实测「实测须挡」一致",
  "backpressure": "丢弃"
}
```

### 54. `GET /对读脊` → HTTP 200（2026-12-05T08:52:57）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "projection": {
    "id": 31,
    "kind": "综合",
    "projection": "深度=30/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=高压须挡[自动投影(深度30对硬30)];实测裁决=实测须挡[深度已过硬水位];打架=否;最近对读回执=第30笔/实测侧/通过/态=在缓/深度29->30;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0",
    "proj_verdict": "高压须挡",
    "proj_block": 1,
    "at": "2026-12-05T00:52:57Z"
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
      "conclusion": "挡",
      "phrase": "高压须挡",
      "block": true,
      "pinned": false,
      "basis": "自动投影(深度30对硬30)",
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
    "conflict": false,
    "conflict_desc": "投影「高压须挡」与实测「实测须挡」一致",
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
        "conclusion": "挡",
        "phrase": "高压须挡",
        "block": true,
        "pinned": false,
        "basis": "自动投影(深度
...[截断，共 4436 字符；完整内容见 duipai-result.json]
```

### 55. `POST /入缓条` → HTTP 200（2026-12-05T08:52:57）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-高深-实测档一致挡"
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
    "conclusion": "挡",
    "phrase": "高压须挡",
    "block": true,
    "pinned": false,
    "basis": "自动投影(深度30对硬30)",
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
  "conflict": false,
  "depth_before": 30,
  "depth_after": 30,
  "depth": 30,
  "truth_verdict_id": 26
}
```

### 56. `POST /入缓真源` → HTTP 200（2026-12-05T08:52:58）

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
    "conclusion": "挡",
    "phrase": "高压须挡",
    "block": true,
    "pinned": false,
    "basis": "自动投影(深度30对硬30)",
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
  "conflict": false,
  "conflict_desc": "投影「高压须挡」与实测「实测须挡」一致"
}
```

### 57. `POST /入缓条` → HTTP 200（2026-12-05T08:52:58）

请求：
```json
{
  "device_id": 1,
  "payload": "齐读10甲-高深-投影档一致挡"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "投影高压须挡：入缓真源=策略投影，本笔按投影挡（实测实测须挡不得翻案）",
  "seq": 31,
  "ok": false,
  "status": "投影拦截",
  "truth_source": "策略投影",
  "truth_source_short": "投影",
  "truth_governing": "projection",
  "projection_verdict": {
    "conclusion": "挡",
    "phrase": "高压须挡",
    "block": true,
    "pinned": false,
    "basis": "自动投影(深度30对硬30)",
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
  "conflict": false,
  "depth_before": 30,
  "depth_after": 30,
  "depth": 30,
  "truth_verdict_id": 27
}
```

### 58. `GET /入缓真源/回执` → HTTP 200（2026-12-05T08:52:58）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
[
  {
    "id": 27,
    "device_id": 1,
    "seq": 31,
    "payload": "齐读10甲-高深-投影档一致挡",
    "truth_source": "策略投影",
    "proj_conclusion": "高压须挡",
    "proj_block": 1,
    "measured_conclusion": "实测须挡",
    "measured_block": 1,
    "conflict": 0,
    "chosen": "投影",
    "ok": 0,
    "status": "投影拦截",
    "depth_before": 30,
    "depth_after": 30,
    "at": "2026-12-05T00:52:58Z",
    "device_name": "脊端甲"
  },
  {
    "id": 26,
    "device_id": 1,
    "seq": 31,
    "payload": "齐读10甲-高深-实测档一致挡",
    "truth_source": "水位实测",
    "proj_conclusion": "高压须挡",
    "proj_block": 1,
    "measured_conclusion": "实测须挡",
    "measured_block": 1,
    "conflict": 0,
    "chosen": "实测",
    "ok": 0,
    "status": "丢弃",
    "depth_before": 30,
    "depth_after": 30,
    "at": "2026-12-05T00:52:57Z",
    "device_name": "脊端甲"
  },
  {
    "id": 25,
    "device_id": 1,
    "seq": 30,
    "payload": "齐读10甲-抬深-22-深29",
    "truth_source": "水位实测",
    "proj_conclusion": "宽松可入",
    "proj_block": 0,
    "measured_conclusion": "实测可入",
    "measured_block": 0,
    "conflict": 0,
    "chosen": "实测",
    "ok": 1,
    "status": "在缓",
    "depth_before": 29,
    "depth_after": 30,
    "at": "2026-12-05T00:52:57Z",
    "device_name": "脊端甲"
  },
  {
    "id": 24,
    "device_id": 1,
    "seq": 29,
    "payload": "齐读10甲-抬深-21-深28",
    "truth_source": "水位实测",
    "proj_conclusion": "宽松可入",
    "proj_block": 0,
    "measured_conclusion": "实测可入",
    "measured_block": 0,
    "conflict": 0,
    "chosen": "实测",
    "ok": 1,
    "status": "在缓",
    "depth_before": 28,
    "depth_after": 29,
    "at": "2026-12-05T00:52:56Z",
    "device_name": "脊端甲"
  },
  {
    "id": 23,
    "device_id": 1,
    "seq": 28,
    "payload": "齐读10甲-抬深-20-深27",
    "truth_source": "水位实测",
    "proj_conclusion": "宽松可入",
    "proj_block": 0,
    "measured_conclusion": "实测可入",
    "measured_block": 0,
    "conflict": 0,
    "chosen": "实测",
    "ok": 1,
    "status": "在缓",
    "depth_before": 27,
    "depth_after": 28,
    "at": "2026-12-05T00:52:56Z",
    "device_name": "脊端甲"
  },
  {
    "id": 22,
    "device_id": 1,
    "seq": 27,
    "payload": "齐读10甲-抬深-19-深26",
    "truth_source": "水位实测",
    "proj_conclusion": "宽松可入",
    "proj_block": 0,
    "measured_conclusion": "实测可入",
    "measured_block": 0,
    "conflict": 0,
    "chosen": "实测",
    "ok": 1,
    "status": "在缓",
    "depth_before": 26,
    "depth_after": 27,

...[截断，共 11049 字符；完整内容见 duipai-result.json]
```

---
生成时间：2026-12-05T08:53:06

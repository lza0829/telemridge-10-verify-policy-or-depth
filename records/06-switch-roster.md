# 06-切端返回（名册→乙端→回甲·成败不改口）

- 袋键：`06-switch-roster`
- 结论：**PASS**
- 检查：31 通过 / 0 失败

## 现场说明

- 乙端旁读快照：{'id': 6, 'device_id': 2, 'seq': 1, 'payload': '乙端夹具-主袋前埋-脊端乙勿动', 'status': '在缓'}；断线签={"device_id": 2, "since": null, "pending": 0, "device_name": "脊端乙", "online": "是"}

## 断言记录

| 结果 | 断言 | 证据/细节 |
| --- | --- | --- |
| ✅ | 端名册列出 1=脊端甲、2=脊端乙 | {"1": "脊端甲", "2": "脊端乙"} |
| ✅ | 切到乙端前看到乙夹具 | 乙夹具缺失 |
| ✅ | 乙端断线签行存在且为在线无积压（since 为空） | {"device_id": 2, "since": null, "pending": 0, "device_name": "脊端乙", "online": "是"} |
| ✅ | 乙端相关补传窗可读（结构含 pending 列表） | {'replay_window_sec': 120, 'pending': []} |
| ✅ | 返回甲后策略页与水位读软/硬/上限同值（同一条 policy 行） | policy=(20,30,40) water=(20,30,40) |
| ✅ | 返回甲后当前真源仍为重开持久的水位实测 | policy=水位实测 water=水位实测 |
| ✅ | 返回甲时深度仍 31、硬上实测阻断场未变 | depth=31 mv=实测须挡 |
| ✅ | 切端返回·甲·实测档笔（应与切端前同判：硬挡丢弃） → HTTP 200 | status=200 body={'reason': '硬水位丢弃（入缓真源=水位实测）', 'seq': 31, 'ok': False, 'status': '丢弃', 'truth_source': '水位实测', 'truth_source_short': '实测', 'truth_governing': 'measured', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 31, 'hard_water': 30}, 'measured_verdict': {'conclusion': '挡', 'phrase': '实测须挡', 'block': True, 'state': '深度已过硬水位', 'reason': '实 |
| ✅ | 回执 ok 与预期一致 | got ok=False status=丢弃 |
| ✅ | 回执状态=丢弃 | got 丢弃 |
| ✅ | 回执真源档=水位实测 | got 水位实测 |
| ✅ | 回执带 truth_verdict_id 留痕 | got 33 |
| ✅ | 回执投影结论=宽松可入 | got 宽松可入 |
| ✅ | 回执实测结论=实测须挡 | got 实测须挡 |
| ✅ | 回执打架标记与现场一致 | got conflict=True |
| ✅ | 回执深度前后值正确 | got 31->31, expect 31->31 |
| ✅ | 切端返回后改选投影档 → HTTP 200 | status=200 body={'truth_source': '策略投影', 'truth_source_mode': '策略投影', 'truth_listen': '策略投影', 'truth_listen_mode': '策略投影', 'listen_truth': '策略投影', 'admit_truth': '策略投影', 'admit_source': '策略投影', 'ingest_source': '策略投影', 'ingest_truth_source': '策略投影', 'truth': '策略投影', 'truth_mode': '策略投影', 'source': '策略投影', 'listen_source': '策略投影', 'listen_mode': '策略投影', 'truth_source_short': '投影', 'truth_source_label': '策略投影（听投影）' |
| ✅ | 切端后再读对读脊：关系仍跟选定真源（投影放/实测挡/打架） | {"truth_source": "策略投影", "truth_source_mode": "策略投影", "truth_listen": "策略投影", "truth_listen_mode": "策略投影", "listen_truth": "策略投影", "admit_truth": "策略投影", "admit_source": "策略投影", "ingest_source": "策略投影", "ingest_truth_source": "策略投影", "truth": "策略投影", "truth_mode": "策略投影", "source": "策略投影", "listen_source": "策略投影", "listen_mode": "策略投影", "truth_source_short": "投影", "truth_source_label": "策略投影（听投影）" |
| ✅ | 切端返回·甲·投影档笔（应放行 31→32） → HTTP 200 | status=200 body={'reason': '投影宽松可入：入缓真源=策略投影，本笔按投影入缓（实测实测须挡不单独改判）', 'seq': 31, 'ok': True, 'status': '在缓', 'truth_source': '策略投影', 'truth_source_short': '投影', 'truth_governing': 'projection', 'projection_verdict': {'conclusion': '放', 'phrase': '宽松可入', 'block': False, 'pinned': True, 'basis': '手拨标定', 'depth': 31, 'hard_water': 30}, 'measured_verdict': {'conclusion': '挡', 'phrase': '实测须挡', 'block': True, 'state': ' |
| ✅ | 回执 ok 与预期一致 | got ok=True status=在缓 |
| ✅ | 回执状态=在缓 | got 在缓 |
| ✅ | 回执真源档=策略投影 | got 策略投影 |
| ✅ | 回执带 truth_verdict_id 留痕 | got 34 |
| ✅ | 回执投影结论=宽松可入 | got 宽松可入 |
| ✅ | 回执实测结论=实测须挡 | got 实测须挡 |
| ✅ | 回执打架标记与现场一致 | got conflict=True |
| ✅ | 回执深度前后值正确 | got 31->32, expect 31->32 |
| ✅ | 切端往返后脊端乙夹具仍与快照逐字段一致 | before={'id': 6, 'device_id': 2, 'seq': 1, 'payload': '乙端夹具-主袋前埋-脊端乙勿动', 'status': '在缓'} after={'id': 6, 'device_id': 2, 'seq': 1, 'payload': '乙端夹具-主袋前埋-脊端乙勿动', 'status': '在缓'} |
| ✅ | 乙端入缓行仍只有夹具一行 | device2 rows=1 |
| ✅ | 端名册两端仍在 | [[1, "脊端甲"], [2, "脊端乙"]] |
| ✅ | 末次对读脊原文标出此刻认投影且含最近切端回执 | 深度=32/40;软=20;硬=30;真源听法=策略投影(投影);投影裁决=宽松可入[手拨标定];实测裁决=实测须挡[深度已过硬水位];打架=是;最近对读回执=第31笔/投影侧/通过/态=在缓/深度31->32;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0 |

## 逐笔 HTTP 报文（请求/响应留痕）

### 1. `GET /端名册` → HTTP 200（2026-12-05T08:53:04）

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

### 2. `GET /入缓条` → HTTP 200（2026-12-05T08:53:04）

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

### 3. `GET /断线签` → HTTP 200（2026-12-05T08:53:04）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
[
  {
    "device_id": 1,
    "since": null,
    "pending": 0,
    "device_name": "脊端甲",
    "online": "是"
  },
  {
    "device_id": 2,
    "since": null,
    "pending": 0,
    "device_name": "脊端乙",
    "online": "是"
  }
]
```

### 4. `GET /补传窗` → HTTP 200（2026-12-05T08:53:04）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "replay_window_sec": 120,
  "pending": []
}
```

### 5. `GET /策略页` → HTTP 200（2026-12-05T08:53:04）

请求：
```json
null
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
  "depth": 31,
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
}
```

### 6. `GET /水位读` → HTTP 200（2026-12-05T08:53:04）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 31,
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
  },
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
  "conflict_desc": "投影报「宽松可入」而实测判「实测须挡」，两侧结论相反；本笔入缓只跟当前真源档「水位实测」",
  "backpressure": "丢弃"
}
```

### 7. `POST /入缓条` → HTTP 200（2026-12-05T08:53:05）

请求：
```json
{
  "device_id": 1,
  "payload": "切端返回-甲-返回后实测笔"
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
  "truth_verdict_id": 33
}
```

### 8. `POST /入缓真源` → HTTP 200（2026-12-05T08:53:05）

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
  "conflict_desc": "投影报「宽松可入」而实测判「实测须挡」，两侧结论相反；本笔入缓只跟当前真源档「策略投影」"
}
```

### 9. `GET /对读脊` → HTTP 200（2026-12-05T08:53:05）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "projection": {
    "id": 59,
    "kind": "综合",
    "projection": "深度=31/40;软=20;硬=30;真源听法=策略投影(投影);投影裁决=宽松可入[手拨标定];实测裁决=实测须挡[深度已过硬水位];打架=是;最近对读回执=第31笔/实测侧/挡住/态=丢弃/深度31->31;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0",
    "proj_verdict": "宽松可入",
    "proj_block": 0,
    "at": "2026-12-05T00:53:05Z"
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
    "depth": 31,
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
    "conflict_desc": "投影报「宽松可入」而实测判「实测须挡」，两侧结论相反；本笔入缓只跟当前真源档「策略投影」",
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
        "basis": 
...[截断，共 4472 字符；完整内容见 duipai-result.json]
```

### 10. `POST /入缓条` → HTTP 200（2026-12-05T08:53:05）

请求：
```json
{
  "device_id": 1,
  "payload": "切端返回-甲-返回后投影笔"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "reason": "投影宽松可入：入缓真源=策略投影，本笔按投影入缓（实测实测须挡不单独改判）",
  "seq": 31,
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
  "depth_after": 32,
  "depth": 32,
  "truth_verdict_id": 34
}
```

### 11. `GET /入缓条` → HTTP 200（2026-12-05T08:53:05）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
[
  {
    "id": 32,
    "device_id": 1,
    "seq": 31,
    "payload": "切端返回-甲-返回后投影笔",
    "status": "在缓",
    "at": "2026-12-05T00:53:05Z",
    "device_name": "脊端甲"
  },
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
   
...[截断，共 5368 字符；完整内容见 duipai-result.json]
```

### 12. `GET /端名册` → HTTP 200（2026-12-05T08:53:05）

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

### 13. `GET /对读脊` → HTTP 200（2026-12-05T08:53:05）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "projection": {
    "id": 61,
    "kind": "综合",
    "projection": "深度=32/40;软=20;硬=30;真源听法=策略投影(投影);投影裁决=宽松可入[手拨标定];实测裁决=实测须挡[深度已过硬水位];打架=是;最近对读回执=第31笔/投影侧/通过/态=在缓/深度31->32;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0",
    "proj_verdict": "宽松可入",
    "proj_block": 0,
    "at": "2026-12-05T00:53:05Z"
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
    "depth": 32,
    "projection_verdict": {
      "conclusion": "放",
      "phrase": "宽松可入",
      "block": false,
      "pinned": true,
      "basis": "手拨标定",
      "depth": 32,
      "hard_water": 30
    },
    "measured_verdict": {
      "conclusion": "挡",
      "phrase": "实测须挡",
      "block": true,
      "state": "深度已过硬水位",
      "reason": "实测深度32>=30硬水位，必须挡",
      "depth": 32,
      "soft_water": 20,
      "hard_water": 30,
      "over_soft": true,
      "over_hard": true
    },
    "conflict": true,
    "conflict_desc": "投影报「宽松可入」而实测判「实测须挡」，两侧结论相反；本笔入缓只跟当前真源档「策略投影」",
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
      "depth": 32,
      "soft_water": 20,
      "hard_water": 30,
      "buffer_cap": 40,
      "backpressure": "丢弃",
      "projection_verdict": {
        "conclusion": "放",
        "phrase": "宽松可入",
        "block": false,
        "pinned": true,
        "basis": 
...[截断，共 4472 字符；完整内容见 duipai-result.json]
```

---
生成时间：2026-12-05T08:53:06

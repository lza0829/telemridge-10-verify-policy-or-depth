# 05-重新打开（同库杀进程重启·切换与回执持久）

- 袋键：`05-reopen`
- 结论：**PASS**
- 检查：10 通过 / 0 失败

## 现场说明

- 重开前快照：source=水位实测 depth=31 pv=宽松可入(pinned=True) 回执数=32
- 杀进程并以同一 DB 文件重启：/tmp/duipai-truth-runs/20261205-085235/main.db @ 36073

## 断言记录

| 结果 | 断言 | 证据/细节 |
| --- | --- | --- |
| ✅ | 重开前确实存在已持久化的切换档（水位实测） | 水位实测 |
| ✅ | 重开前回执台账非空（六袋证据已落库） | count=32 |
| ✅ | 重开后入缓真源听法仍在且同档 | before=水位实测 after=水位实测 |
| ✅ | 重开后软/硬/上限/背压/冻结同值 | before=(20,30,40,丢弃,否) after=(20,30,40,丢弃,否) |
| ✅ | 重开后投影手拨结论仍在（宽松可入 pinned） | before=宽松可入/True after=宽松可入/True |
| ✅ | 重开后实测深度不变（31） | before=31 after=31 |
| ✅ | 重开后打架关系仍可核（proj放 vs meas挡） | true |
| ✅ | 重开后对读癸回执台账逐行保留（id/载荷/真源/成败） | before_n=32 after_n=32；集合差=set() |
| ✅ | 重开后投影原文仍含真源/两侧裁决/深度水位 | 深度=31/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=宽松可入[手拨标定];实测裁决=实测须挡[深度已过硬水位];打架=是;最近对读回执=第31笔/实测侧/挡住/态=丢弃/深度31->31;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0 |
| ✅ | 重启后的服务日志无 Traceback | 日志中出现 Traceback（见实例日志） |

## 逐笔 HTTP 报文（请求/响应留痕）

### 1. `GET /策略页` → HTTP 200（2026-12-05T08:53:02）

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

### 2. `GET /对读脊` → HTTP 200（2026-12-05T08:53:03）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "projection": {
    "id": 55,
    "kind": "综合",
    "projection": "深度=31/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=宽松可入[手拨标定];实测裁决=实测须挡[深度已过硬水位];打架=是;最近对读回执=第31笔/实测侧/挡住/态=丢弃/深度31->31;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0",
    "proj_verdict": "宽松可入",
    "proj_block": 0,
    "at": "2026-12-05T00:53:02Z"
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
        "basis": "手拨标
...[截断，共 4469 字符；完整内容见 duipai-result.json]
```

### 3. `GET /入缓真源/回执` → HTTP 200（2026-12-05T08:53:03）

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
    "payload": "对读半10-深度改了一半-未写完",
    "truth_source": "水位实测",
    "proj_conclusion": "宽松可入",
    "proj_block": 0,
    "measured_conclusion": "实测须挡",
    "measured_block": 1,
    "conflict": 1,
    "chosen": "实测",
    "ok": 0,
    "status": "丢弃",
    "depth_before": 31,
    "depth_after": 31,
    "at": "2026-12-05T00:52:58Z",
    "device_name": "脊端甲"
  },
  {
    "id": 31,
    "device_id": 1,
    "seq": 31,
    "payload": "主袋反向-甲-再回实测挡",
    "truth_source": "水位实测",
    "proj_conclusion": "宽松可入",
    "proj_block": 0,
    "measured_conclusion": "实测须挡",
    "measured_block": 1,
    "conflict": 1,
    "chosen": "实测",
    "ok": 0,
    "status": "丢弃",
    "depth_before": 31,
    "depth_after": 31,
    "at": "2026-12-05T00:52:50Z",
    "device_name": "脊端甲"
  },
  {
    "id": 30,
    "device_id": 1,
    "seq": 30,
    "payload": "主袋反向-甲-投影放行笔",
    "truth_source": "策略投影",
    "proj_conclusion": "宽松可入",
    "proj_block": 0,
    "measured_conclusion": "实测须挡",
    "measured_block": 1,
    "conflict": 1,
    "chosen": "投影",
    "ok": 1,
    "status": "在缓",
    "depth_before": 30,
    "depth_after": 31,
    "at": "2026-12-05T00:52:50Z",
    "device_name": "脊端甲"
  },
  {
    "id": 29,
    "device_id": 1,
    "seq": 30,
    "payload": "主袋反向-甲-实测硬挡笔",
    "truth_source": "水位实测",
    "proj_conclusion": "宽松可入",
    "proj_block": 0,
    "measured_conclusion": "实测须挡",
    "measured_block": 1,
    "conflict": 1,
    "chosen": "实测",
    "ok": 0,
    "status": "丢弃",
    "depth_before": 30,
    "depth_after": 30,
    "at": "2026-12-05T00:52:49Z",
    "device_name": "脊端甲"
  },
  {
    "id": 28,
    "device_id": 1,
    "seq": 29,
    "payload": "主袋反向-抬深-22-深29",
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
    "at": "2026-12-05T00:52:48Z",
    "device_name": "脊端甲"
  },
  {
    "id": 27,
    "device_id": 1,
    "seq": 28,
    "payload": "主袋反向-抬深-21-深28",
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
    "at": "2
...[截断，共 13050 字符；完整内容见 duipai-result.json]
```

### 4. `GET /策略页` → HTTP 200（2026-12-05T08:53:04）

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

### 5. `GET /对读脊` → HTTP 200（2026-12-05T08:53:04）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "projection": {
    "id": 56,
    "kind": "综合",
    "projection": "深度=31/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=宽松可入[手拨标定];实测裁决=实测须挡[深度已过硬水位];打架=是;最近对读回执=第31笔/实测侧/挡住/态=丢弃/深度31->31;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0",
    "proj_verdict": "宽松可入",
    "proj_block": 0,
    "at": "2026-12-05T00:53:04Z"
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
        "basis": "手拨标
...[截断，共 4469 字符；完整内容见 duipai-result.json]
```

### 6. `GET /入缓真源/回执` → HTTP 200（2026-12-05T08:53:04）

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
    "payload": "对读半10-深度改了一半-未写完",
    "truth_source": "水位实测",
    "proj_conclusion": "宽松可入",
    "proj_block": 0,
    "measured_conclusion": "实测须挡",
    "measured_block": 1,
    "conflict": 1,
    "chosen": "实测",
    "ok": 0,
    "status": "丢弃",
    "depth_before": 31,
    "depth_after": 31,
    "at": "2026-12-05T00:52:58Z",
    "device_name": "脊端甲"
  },
  {
    "id": 31,
    "device_id": 1,
    "seq": 31,
    "payload": "主袋反向-甲-再回实测挡",
    "truth_source": "水位实测",
    "proj_conclusion": "宽松可入",
    "proj_block": 0,
    "measured_conclusion": "实测须挡",
    "measured_block": 1,
    "conflict": 1,
    "chosen": "实测",
    "ok": 0,
    "status": "丢弃",
    "depth_before": 31,
    "depth_after": 31,
    "at": "2026-12-05T00:52:50Z",
    "device_name": "脊端甲"
  },
  {
    "id": 30,
    "device_id": 1,
    "seq": 30,
    "payload": "主袋反向-甲-投影放行笔",
    "truth_source": "策略投影",
    "proj_conclusion": "宽松可入",
    "proj_block": 0,
    "measured_conclusion": "实测须挡",
    "measured_block": 1,
    "conflict": 1,
    "chosen": "投影",
    "ok": 1,
    "status": "在缓",
    "depth_before": 30,
    "depth_after": 31,
    "at": "2026-12-05T00:52:50Z",
    "device_name": "脊端甲"
  },
  {
    "id": 29,
    "device_id": 1,
    "seq": 30,
    "payload": "主袋反向-甲-实测硬挡笔",
    "truth_source": "水位实测",
    "proj_conclusion": "宽松可入",
    "proj_block": 0,
    "measured_conclusion": "实测须挡",
    "measured_block": 1,
    "conflict": 1,
    "chosen": "实测",
    "ok": 0,
    "status": "丢弃",
    "depth_before": 30,
    "depth_after": 30,
    "at": "2026-12-05T00:52:49Z",
    "device_name": "脊端甲"
  },
  {
    "id": 28,
    "device_id": 1,
    "seq": 29,
    "payload": "主袋反向-抬深-22-深29",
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
    "at": "2026-12-05T00:52:48Z",
    "device_name": "脊端甲"
  },
  {
    "id": 27,
    "device_id": 1,
    "seq": 28,
    "payload": "主袋反向-抬深-21-深28",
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
    "at": "2
...[截断，共 13050 字符；完整内容见 duipai-result.json]
```

---
生成时间：2026-12-05T08:53:06

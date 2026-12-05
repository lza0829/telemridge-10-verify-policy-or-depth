# 04-连看三帧（真源不改口）

- 袋键：`04-three-frames`
- 结论：**PASS**
- 检查：5 通过 / 0 失败

## 现场说明

- 第 1 帧：source=水位实测 depth=31 pv=宽松可入[手拨标定] mv=实测须挡[深度已过硬水位] sha1=0a5facb20a18
- 第 2 帧：source=水位实测 depth=31 pv=宽松可入[手拨标定] mv=实测须挡[深度已过硬水位] sha1=0a5facb20a18
- 第 3 帧：source=水位实测 depth=31 pv=宽松可入[手拨标定] mv=实测须挡[深度已过硬水位] sha1=0a5facb20a18

## 断言记录

| 结果 | 断言 | 证据/细节 |
| --- | --- | --- |
| ✅ | 三帧真源档完全相同（不得帧间改口） | sources=['水位实测', '水位实测', '水位实测'] |
| ✅ | 三帧结构化裁决核心逐帧一致 | cores=[('水位实测', 31, 20, 30, True, '宽松可入', False, True, '手拨标定', '实测须挡', True, '深度已过硬水位'), ('水位实测', 31, 20, 30, True, '宽松可入', False, True, '手拨标定', '实测须挡', True, '深度已过硬水位'), ('水位实测', 31, 20, 30, True, '宽松可入', False, True, '手拨标定', '实测须挡', True, '深度已过硬水位')] |
| ✅ | 三帧投影原文逐字一致（无新写入、无状态漂移） | hashes=['0a5facb20a18', '0a5facb20a18', '0a5facb20a18'] |
| ✅ | 三帧期间真源仍为水位实测（承接半10袋） | 水位实测 |
| ✅ | 水位读三帧核心一致 | [["水位实测", 31, 20, 30, "宽松可入", "实测须挡", true], ["水位实测", 31, 20, 30, "宽松可入", "实测须挡", true], ["水位实测", 31, 20, 30, "宽松可入", "实测须挡", true]] |

## 逐笔 HTTP 报文（请求/响应留痕）

### 1. `GET /对读脊` → HTTP 200（2026-12-05T08:52:59）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "projection": {
    "id": 52,
    "kind": "综合",
    "projection": "深度=31/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=宽松可入[手拨标定];实测裁决=实测须挡[深度已过硬水位];打架=是;最近对读回执=第31笔/实测侧/挡住/态=丢弃/深度31->31;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0",
    "proj_verdict": "宽松可入",
    "proj_block": 0,
    "at": "2026-12-05T00:52:59Z"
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

### 2. `GET /对读脊` → HTTP 200（2026-12-05T08:53:00）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "projection": {
    "id": 53,
    "kind": "综合",
    "projection": "深度=31/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=宽松可入[手拨标定];实测裁决=实测须挡[深度已过硬水位];打架=是;最近对读回执=第31笔/实测侧/挡住/态=丢弃/深度31->31;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0",
    "proj_verdict": "宽松可入",
    "proj_block": 0,
    "at": "2026-12-05T00:53:00Z"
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

### 3. `GET /对读脊` → HTTP 200（2026-12-05T08:53:01）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "projection": {
    "id": 54,
    "kind": "综合",
    "projection": "深度=31/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=宽松可入[手拨标定];实测裁决=实测须挡[深度已过硬水位];打架=是;最近对读回执=第31笔/实测侧/挡住/态=丢弃/深度31->31;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0",
    "proj_verdict": "宽松可入",
    "proj_block": 0,
    "at": "2026-12-05T00:53:01Z"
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

### 4. `GET /水位读` → HTTP 200（2026-12-05T08:53:01）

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

### 5. `GET /水位读` → HTTP 200（2026-12-05T08:53:01）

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

### 6. `GET /水位读` → HTTP 200（2026-12-05T08:53:02）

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

---
生成时间：2026-12-05T08:53:06

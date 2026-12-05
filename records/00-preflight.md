# 00-前置条件与契约探测

- 袋键：`00-preflight`
- 结论：**PASS**
- 检查：22 通过 / 0 失败

## 现场说明

- 投影原文样例：深度=5/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=宽松可入[自动投影(深度5对硬30)];实测裁决=实测可入[深度已回软水位之下];打架=否;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0

## 断言记录

| 结果 | 断言 | 证据/细节 |
| --- | --- | --- |
| ✅ | /api/健康 可达 | {'ok': True, 'product': '遥测脊'} |
| ✅ | 前置：对读脊存在投影原文（非空） | projection='深度=5/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=宽松可入[自动投影(深度5对硬30)];实测裁决=实测可入[深度已回软水位之下];打架=否;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0' |
| ✅ | 前置：水位读存在实测深度 depth（整数） | {'depth': 5, 'buffer_cap': 40, 'soft_water': 20, 'hard_water': 30, 'over_soft': False, 'over_hard': False, 'truth_source': '水位实测', 'truth_source_mode': '水位实测', 'truth_listen': '水位实测', 'truth_listen_mo |
| ✅ | 前置：水位读带软硬水位 | soft=20 hard=30 |
| ✅ | 前置：策略页暴露 truth_source | truth_source='水位实测' |
| ✅ | 非法真源档返回 HTTP 400 | status=400 body={'detail': "入缓真源听法无效：'__不存在的真源档__'（仅支持 策略投影 / 水位实测）"} |
| ✅ | 非法档位被拒后当前真源不变 | before=水位实测 after=水位实测 |
| ✅ | 非法投影裁决返回 HTTP 400 | status=400 body={'detail': "投影裁决无效：'__不是结论__'（仅支持 高压须挡 / 宽松可入 / 自动）"} |
| ✅ | 别名「投影」归一为 策略投影 | status=200 state={'truth_source': '策略投影', 'truth_source_mode': '策略投影', 'truth_listen': '策略投影', 'truth_listen_mode': '策略投影', 'listen_truth': '策略投影', 'admit_truth': '策略投影', 'admit_source': '策略投影', 'ingest_source': '策略投影 |
| ✅ | 构建 bundle 含契约标记 data-testid=truth-source-select | index-egC88TUU.js |
| ✅ | 构建 bundle 含契约标记 data-testid=truth-source-marker | index-egC88TUU.js |
| ✅ | 构建 bundle 含契约标记 data-testid=proj-call-select | index-egC88TUU.js |
| ✅ | 构建 bundle 含契约标记 data-testid=water-truth-source | index-egC88TUU.js |
| ✅ | 构建 bundle 含契约标记 data-testid=water-meas-verdict | index-egC88TUU.js |
| ✅ | 构建 bundle 含契约标记 data-testid=ingest-receipt | index-egC88TUU.js |
| ✅ | 构建 bundle 含契约标记 data-testid=conflict-flag | index-egC88TUU.js |
| ✅ | 构建 bundle 含契约标记 data-testid=last-receipt | index-egC88TUU.js |
| ✅ | 构建 CSS 含新样式类 .source-banner | index-WnbJ-Chz.css |
| ✅ | 构建 CSS 含新样式类 .verdict-card | index-WnbJ-Chz.css |
| ✅ | 构建 CSS 含新样式类 .conflict-banner | index-WnbJ-Chz.css |
| ✅ | 构建 CSS 含新样式类 .receipt-card | index-WnbJ-Chz.css |
| ✅ | 构建 CSS 含新样式类 .truth-explain | index-WnbJ-Chz.css |

## 逐笔 HTTP 报文（请求/响应留痕）

### 1. `GET /健康` → HTTP 200（2026-12-05T08:52:42）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "ok": true,
  "product": "遥测脊"
}
```

### 2. `GET /对读脊` → HTTP 200（2026-12-05T08:52:43）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "projection": {
    "id": 2,
    "kind": "综合",
    "projection": "深度=5/40;软=20;硬=30;真源听法=水位实测(实测);投影裁决=宽松可入[自动投影(深度5对硬30)];实测裁决=实测可入[深度已回软水位之下];打架=否;背压=丢弃;稀样每3条;在线端=2;断线积压=0;回执数=0",
    "proj_verdict": "宽松可入",
    "proj_block": 0,
    "at": "2026-12-05T00:52:42Z"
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

...[截断，共 4039 字符；完整内容见 duipai-result.json]
```

### 3. `GET /水位读` → HTTP 200（2026-12-05T08:52:43）

请求：
```json
null
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "depth": 5,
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
  },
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
  "backpressure": "丢弃"
}
```

### 4. `GET /策略页` → HTTP 200（2026-12-05T08:52:43）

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

### 5. `POST /入缓真源` → HTTP 400（2026-12-05T08:52:43）

请求：
```json
{
  "truth_source": "__不存在的真源档__"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "detail": "入缓真源听法无效：'__不存在的真源档__'（仅支持 策略投影 / 水位实测）"
}
```

### 6. `GET /策略页` → HTTP 200（2026-12-05T08:52:43）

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

### 7. `POST /对读脊/投影裁决` → HTTP 400（2026-12-05T08:52:43）

请求：
```json
{
  "verdict": "__不是结论__"
}
```
响应（节选，完整见 duipai-result.json）：
```json
{
  "detail": "投影裁决无效：'__不是结论__'（仅支持 高压须挡 / 宽松可入 / 自动）"
}
```

### 8. `POST /入缓真源` → HTTP 200（2026-12-05T08:52:43）

请求：
```json
{
  "truth_source": "投影"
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

### 9. `POST /入缓真源` → HTTP 200（2026-12-05T08:52:43）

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

---
生成时间：2026-12-05T08:53:06

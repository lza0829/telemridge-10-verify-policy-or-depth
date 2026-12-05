from __future__ import annotations
import sqlite3
from app.services.common import now

# ============================================================================
# 入缓真源听法（策略页新增切换）
#
#   策略投影 TRUTH_PROJECTION：入缓成败只认对读脊投影原文给出的投影结论，
#       实测深度再低或再高，都不得单独把成败改成相反。
#   水位实测 TRUTH_MEASURED：入缓成败只认当前实测深度相对软/硬水位的可核关系，
#       投影仍写高压、深度已回软下就不得挡；深度已过硬也不得放行。
#
# 两档是同一枚开关的两个位置，持久化在 policy.truth_source，跨刷新/重开/切端不变。
# ============================================================================

TRUTH_PROJECTION = "策略投影"
TRUTH_MEASURED = "水位实测"
TRUTH_PROJECTION_SHORT = "投影"
TRUTH_MEASURED_SHORT = "实测"

# 投影结论的原文口径（题面措辞；具体拼句不做硬性规定，这里固定为可核短语）。
PROJ_BLOCK = "高压须挡"
PROJ_ALLOW = "宽松可入"

# 实测结论口径。
MEAS_BLOCK = "实测须挡"
MEAS_ALLOW = "实测可入"

_TRUTH_ALIASES = {
    # 策略投影档
    "策略投影": TRUTH_PROJECTION,
    "投影": TRUTH_PROJECTION,
    "听投影": TRUTH_PROJECTION,
    "认投影": TRUTH_PROJECTION,
    "投影为准": TRUTH_PROJECTION,
    "投影侧": TRUTH_PROJECTION,
    "policy": TRUTH_PROJECTION,
    "projection": TRUTH_PROJECTION,
    "proj": TRUTH_PROJECTION,
    "verify": TRUTH_PROJECTION,
    "strategy": TRUTH_PROJECTION,
    "策略": TRUTH_PROJECTION,
    # 水位实测档
    "水位实测": TRUTH_MEASURED,
    "实测": TRUTH_MEASURED,
    "听实测": TRUTH_MEASURED,
    "认实测": TRUTH_MEASURED,
    "实测为准": TRUTH_MEASURED,
    "深度": TRUTH_MEASURED,
    "水位": TRUTH_MEASURED,
    "water": TRUTH_MEASURED,
    "watermark": TRUTH_MEASURED,
    "measured": TRUTH_MEASURED,
    "depth": TRUTH_MEASURED,
    "real": TRUTH_MEASURED,
    "live": TRUTH_MEASURED,
}

# 写策略/单独切换时允许携带真源档的字段名（兼容不同对读方命名）。
TRUTH_SOURCE_KEYS = (
    "truth_source",
    "truth_source_mode",
    "truth_listen",
    "truth_listen_mode",
    "listen_truth",
    "admit_truth",
    "admit_source",
    "ingest_source",
    "ingest_truth_source",
    "truth",
    "truth_mode",
    "source",
    "listen_source",
    "listen_mode",
    "入缓真源",
    "入缓真源听法",
    "真源听法",
    "真源档",
    "真源",
)

_PROJ_VERDICT_ALIASES = {
    PROJ_BLOCK: PROJ_BLOCK,
    "高压": PROJ_BLOCK,
    "高压须挡": PROJ_BLOCK,
    "须挡": PROJ_BLOCK,
    "挡": PROJ_BLOCK,
    "拦截": PROJ_BLOCK,
    "阻断": PROJ_BLOCK,
    "禁入": PROJ_BLOCK,
    "高压挡": PROJ_BLOCK,
    "block": PROJ_BLOCK,
    "blocked": PROJ_BLOCK,
    "deny": PROJ_BLOCK,
    "reject": PROJ_BLOCK,
    "refuse": PROJ_BLOCK,
    "high": PROJ_BLOCK,
    "highpressure": PROJ_BLOCK,
    PROJ_ALLOW: PROJ_ALLOW,
    "宽松": PROJ_ALLOW,
    "宽松可入": PROJ_ALLOW,
    "可入": PROJ_ALLOW,
    "放行": PROJ_ALLOW,
    "放入": PROJ_ALLOW,
    "允许": PROJ_ALLOW,
    "allow": PROJ_ALLOW,
    "allowed": PROJ_ALLOW,
    "admit": PROJ_ALLOW,
    "pass": PROJ_ALLOW,
    "low": PROJ_ALLOW,
    "loose": PROJ_ALLOW,
}

_PROJ_CLEAR_TOKENS = ("自动", "auto", "clear", "reset", "默认", "恢复")


def normalize_truth_source(value) -> str | None:
    """把各种写法的入缓真源归一到 策略投影 / 水位实测；无法识别返回 None。"""
    if value is None:
        return None
    if isinstance(value, bool):
        # True 视为投影档（“听投影”），False 视为实测档。
        return TRUTH_PROJECTION if value else TRUTH_MEASURED
    if isinstance(value, (int, float)):
        return TRUTH_PROJECTION if int(value) == 1 else TRUTH_MEASURED
    s = str(value).strip()
    if not s:
        return None
    if s in (TRUTH_PROJECTION, TRUTH_MEASURED, TRUTH_PROJECTION_SHORT, TRUTH_MEASURED_SHORT):
        return TRUTH_PROJECTION if s in (TRUTH_PROJECTION, TRUTH_PROJECTION_SHORT) else TRUTH_MEASURED
    key = s.lower().replace(" ", "").replace("_", "").replace("-", "")
    if key in _TRUTH_ALIASES:
        return _TRUTH_ALIASES[key]
    if key in ("true", "yes", "on", "1", "y", "t"):
        return TRUTH_PROJECTION
    if key in ("false", "no", "off", "0", "n", "f"):
        return TRUTH_MEASURED
    # 兜底子串：显式“投影/策略”优先，其次“实测/深度/水位”。
    if any(tok in s for tok in ("策略投影", "投影", "策略", "proj", "policy")):
        return TRUTH_PROJECTION
    if any(tok in s for tok in ("水位实测", "实测", "深度", "水位", "measured", "depth", "water")):
        return TRUTH_MEASURED
    return None


def extract_truth_source(body) -> str | None:
    """从 Pydantic 模型（含额外字段）中取出真源档原始值。"""
    dumped = {}
    try:
        dumped = body.model_dump()
    except Exception:
        dumped = dict(getattr(body, "__dict__", {}) or {})
    for key in TRUTH_SOURCE_KEYS:
        if key in dumped and dumped[key] is not None:
            return dumped[key]
    extras = getattr(body, "model_extra", None) or {}
    for key, value in extras.items():
        if value is None:
            continue
        kl = str(key).lower()
        if kl in TRUTH_SOURCE_KEYS or str(key) in TRUTH_SOURCE_KEYS:
            return value
        # 任意 truth*/source* 开关字段（truth_source 已显式声明）。
        if kl.startswith("truth") or kl.endswith("source"):
            mode = normalize_truth_source(value)
            if mode is not None:
                return value
    return None


def normalize_proj_verdict(value) -> str | None:
    """归一投影拨档结论到 高压须挡 / 宽松可入；清除（自动）返回特殊串 '自动'；无法识别 None。"""
    if value is None:
        return None
    if isinstance(value, bool):
        return PROJ_BLOCK if value else PROJ_ALLOW
    if isinstance(value, (int, float)):
        return PROJ_BLOCK if int(value) == 1 else PROJ_ALLOW
    s = str(value).strip()
    if not s:
        return None
    low = s.lower().replace(" ", "").replace("_", "").replace("-", "")
    if any(tok in low for tok in _PROJ_CLEAR_TOKENS) or s in ("自动", "清除"):
        return "自动"
    if s in (PROJ_BLOCK, PROJ_ALLOW):
        return s
    if low in _PROJ_VERDICT_ALIASES:
        return _PROJ_VERDICT_ALIASES[low]
    if any(tok in s for tok in ("高压", "须挡", "拦截", "阻断", "禁入")):
        return PROJ_BLOCK
    if any(tok in s for tok in ("宽松", "可入", "放行", "允许")):
        return PROJ_ALLOW
    return None


def get_policy(conn: sqlite3.Connection) -> sqlite3.Row:
    return conn.execute("SELECT * FROM policy WHERE id=1").fetchone()


def active_depth(conn: sqlite3.Connection) -> int:
    row = conn.execute(
        "SELECT COUNT(*) AS c FROM buffer_rows WHERE status IN ('在缓','待补')"
    ).fetchone()
    return int(row["c"] or 0)


def next_seq(conn: sqlite3.Connection, device_id: int) -> int:
    row = conn.execute(
        "SELECT COALESCE(MAX(seq),0) AS m FROM buffer_rows WHERE device_id=?",
        (device_id,),
    ).fetchone()
    return int(row["m"] or 0) + 1


def add_event(conn: sqlite3.Connection, device_id: int | None, kind: str, detail: str) -> None:
    conn.execute(
        "INSERT INTO events(device_id, kind, detail, at) VALUES (?,?,?,?)",
        (device_id, kind, detail, now()),
    )


def validate_water_levels(fields: dict) -> None:
    cap = int(fields["buffer_cap"])
    soft = int(fields["soft_water"])
    hard = int(fields["hard_water"])
    if cap < 1:
        raise ValueError("缓冲上限必须为正整数")
    if soft < 0 or hard < 0:
        raise ValueError("水位不能为负")
    if soft > hard:
        raise ValueError("软水位不得高于硬水位")
    if int(fields["downsample_n"]) < 1:
        raise ValueError("稀样间隔必须为正整数")
    if int(fields["replay_window_sec"]) < 0:
        raise ValueError("补传窗秒不能为负")


# ----------------------------------------------------------------------------
# 两侧结论：投影侧（对读脊投影原文）与实测侧（深度↔软硬水位）
# ----------------------------------------------------------------------------

def get_proj_call(conn: sqlite3.Connection) -> sqlite3.Row | None:
    return conn.execute("SELECT * FROM proj_call WHERE id=1").fetchone()


def set_proj_call(conn: sqlite3.Connection, verdict: str | None, pinned: bool) -> None:
    exists = get_proj_call(conn)
    ts = now()
    if exists is None:
        conn.execute(
            "INSERT INTO proj_call(id, verdict, pinned, at) VALUES (1,?,?,?)",
            (verdict, "是" if pinned else "否", ts),
        )
    else:
        conn.execute(
            "UPDATE proj_call SET verdict=?, pinned=?, at=? WHERE id=1",
            (verdict, "是" if pinned else "否", ts),
        )


def auto_projection_verdict(depth: int, hard_water: int) -> str:
    """投影未被手拨时的默认投影口径：按硬水位保护线给出投影结论。"""
    return PROJ_BLOCK if depth >= int(hard_water) else PROJ_ALLOW


def projection_verdict(conn: sqlite3.Connection, pol: sqlite3.Row | dict | None = None,
                      depth: int | None = None) -> dict:
    """投影侧结论。手拨标定优先（打架夹具在页面上的造法），否则随深度对硬水位自动投影。"""
    if pol is None:
        pol = get_policy(conn)
    if depth is None:
        depth = active_depth(conn)
    hard = int(pol["hard_water"])
    call = get_proj_call(conn)
    pinned = bool(call is not None and call["pinned"] == "是" and call["verdict"])
    if pinned:
        phrase = call["verdict"]
        block = phrase == PROJ_BLOCK
        basis = "手拨标定"
    else:
        phrase = auto_projection_verdict(depth, hard)
        block = phrase == PROJ_BLOCK
        basis = f"自动投影(深度{depth}对硬{hard})"
    return {
        "conclusion": "挡" if block else "放",
        "phrase": phrase,
        "block": block,
        "pinned": pinned,
        "basis": basis,
        "depth": depth,
        "hard_water": hard,
    }


def measured_verdict(conn: sqlite3.Connection, pol: sqlite3.Row | dict | None = None,
                     depth: int | None = None) -> dict:
    """实测侧结论：当前深度相对软/硬水位的可核关系。

    硬规则（题面两条硬保证）：
      depth >= hard_water            -> 实测须挡（不得放行）
      depth <  soft_water            -> 实测可入（不得挡）
      soft <= depth < hard           -> 过软未过硬，仍可入（软线预警），与基线硬保护一致。
    """
    if pol is None:
        pol = get_policy(conn)
    if depth is None:
        depth = active_depth(conn)
    soft = int(pol["soft_water"])
    hard = int(pol["hard_water"])
    if depth >= hard:
        return {
            "conclusion": "挡",
            "phrase": MEAS_BLOCK,
            "block": True,
            "state": "深度已过硬水位",
            "reason": f"实测深度{depth}>={hard}硬水位，必须挡",
            "depth": depth, "soft_water": soft, "hard_water": hard,
            "over_soft": True, "over_hard": True,
        }
    if depth < soft:
        return {
            "conclusion": "放",
            "phrase": MEAS_ALLOW,
            "block": False,
            "state": "深度已回软水位之下",
            "reason": f"实测深度{depth}<{soft}软水位，必须放行，不得挡",
            "depth": depth, "soft_water": soft, "hard_water": hard,
            "over_soft": False, "over_hard": False,
        }
    return {
        "conclusion": "放",
        "phrase": MEAS_ALLOW,
        "block": False,
        "state": "过软未过硬",
        "reason": f"实测深度{depth}介于软{soft}/硬{hard}之间，未触硬保护，可入并作软线预警",
        "depth": depth, "soft_water": soft, "hard_water": hard,
        "over_soft": True, "over_hard": False,
    }


def truth_alias_fields(source: str) -> dict:
    """真源档在各读接口上的同值别名键，便于不同对读方按各自命名取用。"""
    short = TRUTH_PROJECTION_SHORT if source == TRUTH_PROJECTION else TRUTH_MEASURED_SHORT
    return {
        "truth_source": source,
        "truth_source_mode": source,
        "truth_listen": source,
        "truth_listen_mode": source,
        "listen_truth": source,
        "admit_truth": source,
        "admit_source": source,
        "ingest_source": source,
        "ingest_truth_source": source,
        "truth": source,
        "truth_mode": source,
        "source": source,
        "listen_source": source,
        "listen_mode": source,
        "truth_source_short": short,
        "truth_source_label": f"{source}（听{short}）",
        "truth_governing": "projection" if source == TRUTH_PROJECTION else "measured",
    }


def truth_state(conn: sqlite3.Connection, pol: sqlite3.Row | dict | None = None,
                depth: int | None = None) -> dict:
    """同一次刷新里看的全套真源对读状态：档位 + 投影结论 + 实测结论 + 是否打架。"""
    if pol is None:
        pol = get_policy(conn)
    if depth is None:
        depth = active_depth(conn)
    raw_source = pol["truth_source"] if "truth_source" in pol.keys() else None
    source = normalize_truth_source(raw_source) or TRUTH_MEASURED
    pv = projection_verdict(conn, pol, depth)
    mv = measured_verdict(conn, pol, depth)
    conflict = bool(pv["block"] != mv["block"])
    return {
        **truth_alias_fields(source),
        "depth": depth,
        "soft_water": int(pol["soft_water"]),
        "hard_water": int(pol["hard_water"]),
        "buffer_cap": int(pol["buffer_cap"]),
        "backpressure": pol["backpressure"],
        "projection_verdict": pv,
        "measured_verdict": mv,
        "conflict": conflict,
        "conflict_desc": (
            f"投影报「{pv['phrase']}」而实测判「{mv['phrase']}」，两侧结论相反；"
            f"本笔入缓只跟当前真源档「{source}」"
            if conflict else
            f"投影「{pv['phrase']}」与实测「{mv['phrase']}」一致"
        ),
    }


def policy_payload(conn: sqlite3.Connection) -> dict:
    """策略行 + 入缓真源对读旁读字段（别名键便于对读方取用）。"""
    pol = dict(get_policy(conn))
    state = truth_state(conn, pol=pol)
    for key, value in state.items():
        pol.setdefault(key, value)
    # 顶层再铺一份关键裁决，方便页面与脚本直接取用。
    pol["projection_verdict"] = state["projection_verdict"]
    pol["measured_verdict"] = state["measured_verdict"]
    pol["conflict"] = state["conflict"]
    pol["truth_state"] = state
    return pol


# ----------------------------------------------------------------------------
# 真源裁决回执台账（入缓条上对读癸的回执留痕）
# ----------------------------------------------------------------------------

def record_truth_verdict(
    conn: sqlite3.Connection,
    *,
    device_id: int,
    seq: int,
    payload: str,
    source: str,
    pv: dict,
    mv: dict,
    chosen: str,
    ok: bool,
    status: str,
    depth_before: int,
    depth_after: int,
) -> int:
    cur = conn.execute(
        """
        INSERT INTO truth_verdicts(
            device_id, seq, payload, truth_source,
            proj_conclusion, proj_block, measured_conclusion, measured_block,
            conflict, chosen, ok, status, depth_before, depth_after, at
        ) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
        """,
        (
            device_id, seq, payload, source,
            pv["phrase"], 1 if pv["block"] else 0,
            mv["phrase"], 1 if mv["block"] else 0,
            1 if pv["block"] != mv["block"] else 0,
            chosen, 1 if ok else 0, status, depth_before, depth_after, now(),
        ),
    )
    return int(cur.lastrowid)


def latest_truth_verdict(conn: sqlite3.Connection) -> sqlite3.Row | None:
    return conn.execute("SELECT * FROM truth_verdicts ORDER BY id DESC LIMIT 1").fetchone()


def recent_truth_verdicts(conn: sqlite3.Connection, limit: int = 40) -> list[sqlite3.Row]:
    return conn.execute(
        "SELECT t.*, d.name AS device_name FROM truth_verdicts t "
        "JOIN devices d ON d.id=t.device_id ORDER BY t.id DESC LIMIT ?",
        (limit,),
    ).fetchall()


def refresh_verify(conn: sqlite3.Connection) -> None:
    """重建对读脊投影原文。投影句中固定带上两侧结论与当前真源档，保证同一次刷新可核对。"""
    pol = get_policy(conn)
    depth = active_depth(conn)
    online = conn.execute("SELECT COUNT(*) AS c FROM devices WHERE online='是'").fetchone()["c"]
    pending = conn.execute("SELECT COALESCE(SUM(pending),0) AS c FROM disconnects").fetchone()["c"]
    acked = conn.execute("SELECT COUNT(*) AS c FROM acks").fetchone()["c"]
    state = truth_state(conn, pol=pol, depth=depth)
    pv = state["projection_verdict"]
    mv = state["measured_verdict"]
    source_short = state["truth_source_short"]
    last = latest_truth_verdict(conn)
    tail = (
        f"真源听法={state['truth_source']}({source_short});"
        f"投影裁决={pv['phrase']}[{pv['basis']}];"
        f"实测裁决={mv['phrase']}[{mv['state']}];"
        f"打架={'是' if state['conflict'] else '否'}"
    )
    if last is not None:
        tail += (
            f";最近对读回执=第{last['seq']}笔/{last['chosen']}侧/"
            f"{'通过' if last['ok'] else '挡住'}/态={last['status']}"
            f"/深度{last['depth_before']}->{last['depth_after']}"
        )
    proj = (
        f"深度={depth}/{pol['buffer_cap']};软={pol['soft_water']};硬={pol['hard_water']};"
        f"{tail};"
        f"背压={pol['backpressure']};稀样每{pol['downsample_n']}条;"
        f"在线端={online};断线积压={pending};回执数={acked}"
    )
    conn.execute("DELETE FROM verify_proj")
    conn.execute(
        "INSERT INTO verify_proj(kind, projection, proj_verdict, proj_block, at) "
        "VALUES (?,?,?,?,?)",
        ("综合", proj, pv["phrase"], 1 if pv["block"] else 0, now()),
    )


def should_downsample(conn: sqlite3.Connection, device_id: int, seq: int) -> bool:
    pol = get_policy(conn)
    n = max(1, int(pol["downsample_n"]))
    if pol["backpressure"] != "降采样":
        return False
    return seq % n != 1


# ----------------------------------------------------------------------------
# 入缓裁决：唯一真源分支
# ----------------------------------------------------------------------------

def _truth_context(conn: sqlite3.Connection, pol: sqlite3.Row, depth_before: int) -> dict:
    source = normalize_truth_source(pol["truth_source"]) or TRUTH_MEASURED
    pv = projection_verdict(conn, pol, depth_before)
    mv = measured_verdict(conn, pol, depth_before)
    return {
        "source": source,
        "pv": pv,
        "mv": mv,
        "conflict": bool(pv["block"] != mv["block"]),
    }


def _truth_receipt_fields(ctx: dict, *, ok: bool, status: str,
                          depth_before: int, depth_after: int,
                          verdict_id: int | None = None) -> dict:
    source = ctx["source"]
    pv = ctx["pv"]
    mv = ctx["mv"]
    return {
        "ok": ok,
        "status": status,
        "truth_source": source,
        "truth_source_short": TRUTH_PROJECTION_SHORT if source == TRUTH_PROJECTION else TRUTH_MEASURED_SHORT,
        "truth_governing": "projection" if source == TRUTH_PROJECTION else "measured",
        "projection_verdict": pv,
        "measured_verdict": mv,
        "conflict": ctx["conflict"],
        "depth_before": depth_before,
        "depth_after": depth_after,
        "depth": depth_after,
        "truth_verdict_id": verdict_id,
    }


def _block(
    conn: sqlite3.Connection,
    *,
    device_id: int,
    seq: int,
    payload: str,
    ctx: dict,
    reason: str,
    status: str,
    event_kind: str,
    event_detail: str,
) -> dict:
    """统一的“本笔不入缓”裁决出口：不写 buffer_rows，深度不变，留回执台账。"""
    depth_before = ctx["pv"]["depth"]
    vid = record_truth_verdict(
        conn,
        device_id=device_id, seq=seq, payload=payload,
        source=ctx["source"], pv=ctx["pv"], mv=ctx["mv"],
        chosen=TRUTH_PROJECTION_SHORT if ctx["source"] == TRUTH_PROJECTION else TRUTH_MEASURED_SHORT,
        ok=False, status=status,
        depth_before=depth_before, depth_after=depth_before,
    )
    add_event(conn, device_id, event_kind, event_detail)
    refresh_verify(conn)
    return {
        "reason": reason,
        "seq": seq,
        **_truth_receipt_fields(
            ctx, ok=False, status=status,
            depth_before=depth_before, depth_after=depth_before, verdict_id=vid,
        ),
    }


def _admit(
    conn: sqlite3.Connection,
    *,
    device_id: int,
    seq: int,
    payload: str,
    ctx: dict,
    offline: bool,
    reason: str = "已入缓",
) -> dict:
    """统一的“本笔入缓”裁决出口：写 buffer_rows，深度随本笔上升，留回执台账。"""
    depth_before = ctx["pv"]["depth"]
    status = "待补" if offline else "在缓"
    conn.execute(
        "INSERT INTO buffer_rows(device_id, seq, payload, status, at) VALUES (?,?,?,?,?)",
        (device_id, seq, payload, status, now()),
    )
    if offline:
        conn.execute(
            "UPDATE disconnects SET pending=pending+1 WHERE device_id=?",
            (device_id,),
        )
    depth_after = active_depth(conn)
    vid = record_truth_verdict(
        conn,
        device_id=device_id, seq=seq, payload=payload,
        source=ctx["source"], pv=ctx["pv"], mv=ctx["mv"],
        chosen=TRUTH_PROJECTION_SHORT if ctx["source"] == TRUTH_PROJECTION else TRUTH_MEASURED_SHORT,
        ok=True, status=status,
        depth_before=depth_before, depth_after=depth_after,
    )
    add_event(conn, device_id, "入缓", f"seq={seq}|{status}|真源={ctx['source']}")
    refresh_verify(conn)
    return {
        "reason": reason,
        "seq": seq,
        **_truth_receipt_fields(
            ctx, ok=True, status=status,
            depth_before=depth_before, depth_after=depth_after, verdict_id=vid,
        ),
    }


def admit_sample(conn: sqlite3.Connection, device_id: int, payload: str) -> dict:
    pol = get_policy(conn)
    if pol["frozen"] == "是":
        return {"ok": False, "reason": "策略冻结", "status": "拒收"}

    depth_before = active_depth(conn)
    seq = next_seq(conn, device_id)
    disc = conn.execute(
        "SELECT since FROM disconnects WHERE device_id=?", (device_id,)
    ).fetchone()
    offline = bool(disc and disc["since"])

    ctx = _truth_context(conn, pol, depth_before)
    source = ctx["source"]
    pv = ctx["pv"]
    mv = ctx["mv"]

    # ---- 真源档一：策略投影。成败只跟投影结论；实测深度不得单独翻案。 ----
    if source == TRUTH_PROJECTION:
        if pv["block"]:
            return _block(
                conn,
                device_id=device_id, seq=seq, payload=payload, ctx=ctx,
                reason=f"投影{PROJ_BLOCK}：入缓真源=策略投影，本笔按投影挡（实测{mv['phrase']}不得翻案）",
                status="投影拦截",
                event_kind="真源投影挡",
                event_detail=(
                    f"seq={seq}|投影={pv['phrase']}|实测={mv['phrase']}|"
                    f"depth={depth_before}|打架={'是' if ctx['conflict'] else '否'}"
                ),
            )
        # 投影放行：哪怕实测深度已过硬水位，也必须按投影入缓。
        return _admit(
            conn, device_id=device_id, seq=seq, payload=payload, ctx=ctx,
            offline=offline,
            reason=f"投影{PROJ_ALLOW}：入缓真源=策略投影，本笔按投影入缓（实测{mv['phrase']}不单独改判）",
        )

    # ---- 真源档二：水位实测。成败只跟深度↔软硬水位的可核关系；投影文案不得翻案。 ----
    if mv["block"]:
        # 已过硬水位：走背压骨三模式（丢弃/拒收/降采样），与基线硬保护一致。
        bpmode = pol["backpressure"]
        if bpmode == "丢弃":
            return _block(
                conn,
                device_id=device_id, seq=seq, payload=payload, ctx=ctx,
                reason="硬水位丢弃（入缓真源=水位实测）",
                status="丢弃",
                event_kind="背压丢弃",
                event_detail=f"seq={seq}|depth={depth_before}|真源=实测|投影={pv['phrase']}",
            )
        if bpmode == "降采样" and should_downsample(conn, device_id, seq):
            return _block(
                conn,
                device_id=device_id, seq=seq, payload=payload, ctx=ctx,
                reason="稀样跳过（硬水位+降采样，入缓真源=水位实测）",
                status="稀样",
                event_kind="稀样跳过",
                event_detail=f"seq={seq}|depth={depth_before}",
            )
        if bpmode == "拒收":
            return _block(
                conn,
                device_id=device_id, seq=seq, payload=payload, ctx=ctx,
                reason="硬水位拒收（入缓真源=水位实测）",
                status="拒收",
                event_kind="背压拒收",
                event_detail=f"seq={seq}|depth={depth_before}|真源=实测|投影={pv['phrase']}",
            )
        # 降采样稀样命中（seq % n == 1）：继续按实测关系入缓。
    # 深度在软下（必放）或过软未过硬（可入），或硬线下降采样命中：一律入缓。
    return _admit(
        conn, device_id=device_id, seq=seq, payload=payload, ctx=ctx,
        offline=offline,
        reason=(
            f"实测{MEAS_ALLOW}：深度{depth_before}相对软{pol['soft_water']}/硬{pol['hard_water']}可核为可入"
            f"（投影={pv['phrase']}不翻案）"
        ),
    )

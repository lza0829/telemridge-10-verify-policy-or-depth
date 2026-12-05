from __future__ import annotations
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from app.db import db
from app.services.common import now, row_dict
from app.services import telem

router = APIRouter()

TruthInput = str | bool | int | float | None
ProjVerdictInput = str | bool | int | float | None


class IngestIn(BaseModel):
    device_id: int = 1
    payload: str = Field(min_length=1, max_length=80)


class PolicyIn(BaseModel):
    model_config = ConfigDict(extra="allow")

    buffer_cap: int | None = None
    soft_water: int | None = None
    hard_water: int | None = None
    truth_source: TruthInput = None
    truth_source_mode: TruthInput = None
    truth_listen: TruthInput = None
    truth_listen_mode: TruthInput = None
    listen_truth: TruthInput = None
    admit_truth: TruthInput = None
    admit_source: TruthInput = None
    ingest_source: TruthInput = None
    ingest_truth_source: TruthInput = None
    truth: TruthInput = None
    truth_mode: TruthInput = None
    source: TruthInput = None
    listen_source: TruthInput = None
    listen_mode: TruthInput = None
    backpressure: str | None = None
    downsample_n: int | None = None
    replay_window_sec: int | None = None
    frozen: str | None = None


class TruthSourceIn(BaseModel):
    model_config = ConfigDict(extra="allow")

    truth_source: TruthInput = None
    truth_source_mode: TruthInput = None
    truth_listen: TruthInput = None
    truth_listen_mode: TruthInput = None
    listen_truth: TruthInput = None
    admit_truth: TruthInput = None
    admit_source: TruthInput = None
    ingest_source: TruthInput = None
    source: TruthInput = None
    listen_source: TruthInput = None
    listen_mode: TruthInput = None
    truth: TruthInput = None
    mode: TruthInput = None


class ProjCallIn(BaseModel):
    model_config = ConfigDict(extra="allow")

    verdict: ProjVerdictInput = None
    proj_verdict: ProjVerdictInput = None
    projection_verdict: ProjVerdictInput = None
    call: ProjVerdictInput = None
    projection: ProjVerdictInput = None
    pinned: bool | None = None


class DeviceIn(BaseModel):
    device_id: int


class HalfIn(BaseModel):
    device_id: int = 1
    payload: str = Field(min_length=1, max_length=80)


class HalfFinishIn(BaseModel):
    half_id: int
    commit: bool = True


class AckIn(BaseModel):
    device_id: int
    seq: int
    cloud_ref: str = "云回"


@router.get("/端名册")
def list_devices():
    with db() as conn:
        rows = conn.execute("SELECT * FROM devices ORDER BY id").fetchall()
        return [row_dict(r) for r in rows]


@router.post("/端名册/在线")
def set_online(body: DeviceIn):
    with db() as conn:
        conn.execute(
            "UPDATE devices SET online='是', last_seen=? WHERE id=?",
            (now(), body.device_id),
        )
        conn.execute(
            "UPDATE disconnects SET since=NULL WHERE device_id=?",
            (body.device_id,),
        )
        telem.add_event(conn, body.device_id, "上线", "端名册")
        telem.refresh_verify(conn)
        return {"ok": True}


@router.post("/端名册/离线")
def set_offline(body: DeviceIn):
    with db() as conn:
        conn.execute(
            "UPDATE devices SET online='否', last_seen=? WHERE id=?",
            (now(), body.device_id),
        )
        conn.execute(
            "UPDATE disconnects SET since=?, pending=pending WHERE device_id=?",
            (now(), body.device_id),
        )
        # ensure row
        row = conn.execute(
            "SELECT device_id FROM disconnects WHERE device_id=?", (body.device_id,)
        ).fetchone()
        if not row:
            conn.execute(
                "INSERT INTO disconnects(device_id, since, pending) VALUES (?,?,0)",
                (body.device_id, now()),
            )
        else:
            conn.execute(
                "UPDATE disconnects SET since=? WHERE device_id=?",
                (now(), body.device_id),
            )
        telem.add_event(conn, body.device_id, "离线", "断线签")
        telem.refresh_verify(conn)
        return {"ok": True}


@router.get("/入缓条")
def list_buffer():
    with db() as conn:
        rows = conn.execute(
            "SELECT b.*, d.name AS device_name FROM buffer_rows b "
            "JOIN devices d ON d.id=b.device_id ORDER BY b.id DESC LIMIT 80"
        ).fetchall()
        return [row_dict(r) for r in rows]


@router.post("/入缓条")
def ingest(body: IngestIn):
    with db() as conn:
        dev = conn.execute("SELECT id FROM devices WHERE id=?", (body.device_id,)).fetchone()
        if not dev:
            raise HTTPException(404, "无此端")
        return telem.admit_sample(conn, body.device_id, body.payload)


@router.get("/背压骨")
@router.get("/稀样骨")
@router.get("/策略页")
def get_policy():
    with db() as conn:
        return telem.policy_payload(conn)


def _resolve_truth_source(body, current: str) -> str:
    raw = telem.extract_truth_source(body)
    if raw is None:
        return telem.normalize_truth_source(current) or telem.TRUTH_MEASURED
    source = telem.normalize_truth_source(raw)
    if source is None:
        raise HTTPException(
            400,
            f"入缓真源听法无效：{raw!r}（仅支持 策略投影 / 水位实测）",
        )
    return source


@router.post("/策略页")
def set_policy(body: PolicyIn):
    with db() as conn:
        pol = telem.get_policy(conn)
        truth_source = _resolve_truth_source(body, pol["truth_source"])
        fields = {
            "buffer_cap": body.buffer_cap if body.buffer_cap is not None else pol["buffer_cap"],
            "soft_water": body.soft_water if body.soft_water is not None else pol["soft_water"],
            "hard_water": body.hard_water if body.hard_water is not None else pol["hard_water"],
            "truth_source": truth_source,
            "backpressure": body.backpressure or pol["backpressure"],
            "downsample_n": body.downsample_n if body.downsample_n is not None else pol["downsample_n"],
            "replay_window_sec": body.replay_window_sec
            if body.replay_window_sec is not None
            else pol["replay_window_sec"],
            "frozen": body.frozen or pol["frozen"],
        }
        if fields["backpressure"] not in ("丢弃", "拒收", "降采样"):
            raise HTTPException(400, "背压模式无效")
        try:
            telem.validate_water_levels(fields)
        except ValueError as exc:
            # 校验失败发生在 UPDATE 之前：事务回滚，水位/真源/深度均保持原值。
            raise HTTPException(400, str(exc))
        conn.execute(
            """
            UPDATE policy SET buffer_cap=?, soft_water=?, hard_water=?, truth_source=?,
              backpressure=?, downsample_n=?, replay_window_sec=?, frozen=? WHERE id=1
            """,
            (
                fields["buffer_cap"],
                fields["soft_water"],
                fields["hard_water"],
                fields["truth_source"],
                fields["backpressure"],
                fields["downsample_n"],
                fields["replay_window_sec"],
                fields["frozen"],
            ),
        )
        telem.add_event(conn, None, "改策略", str({k: v for k, v in fields.items() if k != "frozen"}))
        telem.refresh_verify(conn)
        return telem.policy_payload(conn)


@router.get("/入缓真源")
def get_truth_source():
    """入缓真源听法 + 同一次刷新里的投影结论/实测结论/打架标记。"""
    with db() as conn:
        return telem.truth_state(conn)


@router.post("/入缓真源")
def set_truth_source(body: TruthSourceIn):
    """单独切换入缓真源（策略投影 / 水位实测），不动软硬水位数字与其他策略。"""
    with db() as conn:
        pol = telem.get_policy(conn)
        source = _resolve_truth_source(body, pol["truth_source"])
        conn.execute("UPDATE policy SET truth_source=? WHERE id=1", (source,))
        telem.add_event(conn, None, "改入缓真源", f"truth_source={source}")
        telem.refresh_verify(conn)
        return telem.truth_state(conn)


@router.get("/入缓真源/回执")
@router.get("/真源回执")
def truth_receipts():
    """入缓条上每一笔对读裁决的回执台账（对读癸成败留痕）。"""
    with db() as conn:
        rows = telem.recent_truth_verdicts(conn)
        return [row_dict(r) for r in rows]


@router.post("/对读脊/投影裁决")
def set_projection_call(body: ProjCallIn):
    """标定对读脊投影结论（页面上造投影/实测打架的真实入口；不是改接口返回的一句话）。

    verdict 传 高压须挡/宽松可入（及各种别名）即手拨投影档；
    传 自动/auto/clear 则解除手拨，投影恢复随深度对硬水位自动生成。
    """
    with db() as conn:
        raw = body.verdict
        for key in ("proj_verdict", "projection_verdict", "call", "projection"):
            val = getattr(body, key, None)
            if val is not None:
                raw = val
                break
        normalized = telem.normalize_proj_verdict(raw)
        if normalized is None:
            raise HTTPException(
                400,
                f"投影裁决无效：{raw!r}（仅支持 高压须挡 / 宽松可入 / 自动）",
            )
        if normalized == "自动":
            telem.set_proj_call(conn, None, pinned=False)
            telem.add_event(conn, None, "投影自动", "解除手拨，投影随深度自动")
        else:
            telem.set_proj_call(conn, normalized, pinned=True)
            telem.add_event(conn, None, "投影拨档", f"projection={normalized}")
        telem.refresh_verify(conn)
        return telem.truth_state(conn)


@router.get("/水位读")
def watermark():
    with db() as conn:
        state = telem.truth_state(conn)
        pol = telem.get_policy(conn)
        return {
            "depth": state["depth"],
            "buffer_cap": state["buffer_cap"],
            "soft_water": state["soft_water"],
            "hard_water": state["hard_water"],
            "over_soft": state["measured_verdict"]["over_soft"],
            "over_hard": state["measured_verdict"]["over_hard"],
            # 真源档与两侧裁决：水位读必须看得出裁决站在哪一边。
            **telem.truth_alias_fields(state["truth_source"]),
            "truth_source": state["truth_source"],
            "truth_state": state,
            "projection_verdict": state["projection_verdict"],
            "measured_verdict": state["measured_verdict"],
            "conflict": state["conflict"],
            "conflict_desc": state["conflict_desc"],
            "backpressure": pol["backpressure"],
        }


@router.get("/断线签")
def disconnects():
    with db() as conn:
        rows = conn.execute(
            "SELECT d.*, dev.name AS device_name, dev.online FROM disconnects d "
            "JOIN devices dev ON dev.id=d.device_id ORDER BY d.device_id"
        ).fetchall()
        return [row_dict(r) for r in rows]


@router.get("/补传窗")
def replay_window():
    with db() as conn:
        pol = telem.get_policy(conn)
        pending = conn.execute(
            "SELECT b.*, d.name AS device_name FROM buffer_rows b "
            "JOIN devices d ON d.id=b.device_id WHERE b.status='待补' ORDER BY b.id"
        ).fetchall()
        return {
            "replay_window_sec": pol["replay_window_sec"],
            "pending": [row_dict(r) for r in pending],
        }


@router.post("/补传窗/推送")
def replay_push(body: DeviceIn):
    with db() as conn:
        pol = telem.get_policy(conn)
        rows = conn.execute(
            "SELECT * FROM buffer_rows WHERE device_id=? AND status='待补' ORDER BY seq",
            (body.device_id,),
        ).fetchall()
        sent = 0
        for r in rows:
            conn.execute(
                "UPDATE buffer_rows SET status='已发' WHERE id=?",
                (r["id"],),
            )
            conn.execute(
                "INSERT INTO acks(device_id, seq, cloud_ref, at) VALUES (?,?,?,?)",
                (r["device_id"], r["seq"], f"补传-{r['seq']}", now()),
            )
            sent += 1
        conn.execute(
            "UPDATE disconnects SET pending=0, since=NULL WHERE device_id=?",
            (body.device_id,),
        )
        conn.execute(
            "UPDATE devices SET online='是', last_seen=? WHERE id=?",
            (now(), body.device_id),
        )
        telem.add_event(
            conn, body.device_id, "补传", f"sent={sent}|window={pol['replay_window_sec']}"
        )
        telem.refresh_verify(conn)
        return {"ok": True, "sent": sent}


@router.get("/回执核")
def list_acks():
    with db() as conn:
        rows = conn.execute(
            "SELECT a.*, d.name AS device_name FROM acks a "
            "JOIN devices d ON d.id=a.device_id ORDER BY a.id DESC LIMIT 80"
        ).fetchall()
        return [row_dict(r) for r in rows]


@router.post("/回执核")
def post_ack(body: AckIn):
    with db() as conn:
        row = conn.execute(
            "SELECT id FROM buffer_rows WHERE device_id=? AND seq=?",
            (body.device_id, body.seq),
        ).fetchone()
        if not row:
            raise HTTPException(404, "无此缓冲序")
        conn.execute(
            "UPDATE buffer_rows SET status='已发' WHERE device_id=? AND seq=?",
            (body.device_id, body.seq),
        )
        conn.execute(
            "INSERT INTO acks(device_id, seq, cloud_ref, at) VALUES (?,?,?,?)",
            (body.device_id, body.seq, body.cloud_ref, now()),
        )
        telem.add_event(conn, body.device_id, "回执", f"seq={body.seq}")
        telem.refresh_verify(conn)
        return {"ok": True}


@router.get("/半缓途")
def list_half():
    with db() as conn:
        rows = conn.execute(
            "SELECT h.*, d.name AS device_name FROM half_ingest h "
            "JOIN devices d ON d.id=h.device_id ORDER BY h.id DESC LIMIT 40"
        ).fetchall()
        return [row_dict(r) for r in rows]


@router.post("/半缓途/开始")
def half_start(body: HalfIn):
    with db() as conn:
        cur = conn.execute(
            "INSERT INTO half_ingest(device_id, payload, status, at) VALUES (?,?, '进行中', ?)",
            (body.device_id, body.payload, now()),
        )
        telem.add_event(conn, body.device_id, "半缓起", body.payload)
        return {"ok": True, "half_id": cur.lastrowid}


@router.post("/半缓途/收口")
def half_finish(body: HalfFinishIn):
    with db() as conn:
        row = conn.execute(
            "SELECT * FROM half_ingest WHERE id=?", (body.half_id,)
        ).fetchone()
        if not row:
            raise HTTPException(404, "无半缓")
        if row["status"] != "进行中":
            raise HTTPException(400, "非进行中")
        if body.commit:
            result = telem.admit_sample(conn, int(row["device_id"]), row["payload"])
            if result.get("ok"):
                # 收口成功：半缓写完，落“已收口”。
                conn.execute(
                    "UPDATE half_ingest SET status='已收口' WHERE id=?",
                    (body.half_id,),
                )
            else:
                # 深度这一笔改失败：不把半缓标成终态，留在“未写完的那一下”（进行中），
                # 投影与水位读都因本笔未写入而回到改前，可重试收口或回退。
                conn.execute(
                    "UPDATE half_ingest SET status='进行中' WHERE id=?",
                    (body.half_id,),
                )
                telem.add_event(
                    conn, int(row["device_id"]), "半缓收口未入",
                    f"half={body.half_id}|reason={result.get('reason','')}",
                )
            return {"ok": True, "admit": result, "half_status": "已收口" if result.get("ok") else "进行中"}
        conn.execute(
            "UPDATE half_ingest SET status='已回退' WHERE id=?",
            (body.half_id,),
        )
        telem.add_event(conn, int(row["device_id"]), "半缓回退", f"id={body.half_id}")
        return {"ok": True, "admit": None, "half_status": "已回退"}


@router.post("/急抛钮")
def force_drop():
    with db() as conn:
        cur = conn.execute(
            "UPDATE buffer_rows SET status='丢弃' WHERE status IN ('在缓','待补')"
        )
        n = cur.rowcount
        conn.execute("UPDATE disconnects SET pending=0")
        telem.add_event(conn, None, "急抛", f"n={n}")
        telem.refresh_verify(conn)
        return {"ok": True, "dropped": n}


@router.get("/对读脊")
def verify():
    with db() as conn:
        telem.refresh_verify(conn)
        row = conn.execute(
            "SELECT * FROM verify_proj ORDER BY id DESC LIMIT 1"
        ).fetchone()
        state = telem.truth_state(conn)
        water = telem.policy_payload(conn)
        last_truth = telem.latest_truth_verdict(conn)
        return {
            "projection": row_dict(row),
            "watermark": water,
            "truth": state,
            "last_truth_verdict": row_dict(last_truth),
        }


@router.get("/事件")
def events():
    with db() as conn:
        rows = conn.execute(
            "SELECT * FROM events ORDER BY id DESC LIMIT 100"
        ).fetchall()
        return [row_dict(r) for r in rows]

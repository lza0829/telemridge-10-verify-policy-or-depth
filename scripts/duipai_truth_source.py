#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
duipai_truth_source.py — 遥测脊「入缓真源听法」六袋对拍验收脚本（仅标准库）

题面要求六个场景都要留下记录：
  01 主袋对读癸   同一场投影/深度打架，切档前后对读癸成败必须相反；
                   紧跟着的第二笔对读癸仍跟同一真源；乙端夹具不得被甲改写。
  02 齐读10甲     独立实例/独立库：投影与深度一致时，两档都不得无故打架。
  03 对读半10     半缓途收口那一笔失败，半缓留在「进行中」，投影/水位读回到改前。
  04 连看三帧     连续三次 /对读脊，真源档与两侧裁决不得改口。
  05 重新打开     杀掉后端进程、用同一 DB 文件重启：切换、拨档、深度、回执台账仍在。
  06 切端返回     端名册 → 乙端旁读 → 回甲再写对读癸：成败不改口，关系仍跟选定真源。

默认模式：自动在本机选空闲端口，用全新临时 DB 各起一个 uvicorn 实例
（主袋/半10/三帧/重开/切端共用实例 A；齐读10甲使用完全独立的实例 B + 独立库），
跑完把逐笔报文与判定写入 /workspace/records/（JSON + Markdown），任一断言失败退出码 1。

也可对已在运行的栈做只读契约探测：
  python3 duipai_truth_source.py --base-url http://127.0.0.1:13100
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT / "backend"
FRONTEND_DIST = ROOT / "frontend" / "dist"
RECORDS_DIR = ROOT / "records"

API_PREFIX = "/api"
CANON_PROJ = "策略投影"
CANON_MEAS = "水位实测"
SHORT_PROJ = "投影"
SHORT_MEAS = "实测"
PROJ_BLOCK = "高压须挡"
PROJ_ALLOW = "宽松可入"
MEAS_BLOCK = "实测须挡"
MEAS_ALLOW = "实测可入"

YI_FIXTURE_PAYLOAD = "乙端夹具-主袋前埋-脊端乙勿动"
MAIN_P1 = "主袋对读癸-甲-第1笔"
MAIN_P2 = "主袋对读癸-甲-第2笔"
MAIN_SWITCH_MEAS = "主袋对读癸-甲-切到实测笔"
MAIN_BACK_PROJ = "主袋对读癸-甲-拨回投影笔"
RAISE_PREFIX = "主袋反向-抬深"
HIGH_MEAS_BLOCK = "主袋反向-甲-实测硬挡笔"
HIGH_PROJ_ADMIT = "主袋反向-甲-投影放行笔"
HIGH_MEAS_BLOCK2 = "主袋反向-甲-再回实测挡"
QIDU_LOW_MEAS = "齐读10甲-低深-实测档一致笔"
QIDU_LOW_PROJ = "齐读10甲-低深-投影档一致笔"
QIDU_RAISE_PREFIX = "齐读10甲-抬深"
QIDU_HIGH_MEAS = "齐读10甲-高深-实测档一致挡"
QIDU_HIGH_PROJ = "齐读10甲-高深-投影档一致挡"
HALF_PAYLOAD = "对读半10-深度改了一半-未写完"
ROSTER_BACK_MEAS = "切端返回-甲-返回后实测笔"
ROSTER_BACK_PROJ = "切端返回-甲-返回后投影笔"

BAG_META = [
    ("00-preflight", "00-前置条件与契约探测", "00-preflight.md"),
    ("01-main-bag", "01-主袋对读癸（打架双朝向·连续第二笔·切档相反·乙夹具不动）", "01-main-bag.md"),
    ("02-qidu-10jia", "02-齐读10甲（独立袋·两侧一致·两档都不打架）", "02-qidu-10jia.md"),
    ("03-half-10", "03-对读半10（收口失败·半缓留在进行中·读面回到改前）", "03-half-10.md"),
    ("04-three-frames", "04-连看三帧（真源不改口）", "04-three-frames.md"),
    ("05-reopen", "05-重新打开（同库杀进程重启·切换与回执持久）", "05-reopen.md"),
    ("06-switch-roster", "06-切端返回（名册→乙端→回甲·成败不改口）", "06-switch-roster.md"),
]


class BagFail(Exception):
    """袋内硬性断言失败：本袋终止，由编排层记录后继续下一袋。"""


# ---------------------------------------------------------------------------
# 记录器
# ---------------------------------------------------------------------------

class Recorder:
    def __init__(self, records_dir: Path, run_dir: Path, mode: str, servers: list[dict]):
        self.records_dir = records_dir
        self.run_dir = run_dir
        self.mode = mode
        self.servers = servers
        self.started = datetime.now()
        self.ts = self.started.strftime("%Y%m%d-%H%M%S")
        self.bags: dict[str, dict] = {
            key: {"key": key, "title": title, "file": fname,
                  "checks": [], "notes": [], "traffic": [], "error": None,
                  "started_at": None, "elapsed": 0.0}
            for key, title, fname in BAG_META
        }
        self.clients: dict[str, list["Client"]] = {key: [] for key, _, _ in BAG_META}

    def check(self, bag: str, name: str, ok: bool, detail: str = "") -> bool:
        rec = self.bags[bag]["checks"]
        item = {"name": name, "ok": bool(ok), "detail": str(detail)[:800]}
        rec.append(item)
        flag = "PASS" if ok else "FAIL"
        print(f"    [{flag}] {name}" + (f" — {detail}" if detail and not ok else ""))
        return bool(ok)

    def require(self, bag: str, name: str, cond: bool, detail: str = "") -> None:
        if not self.check(bag, name, cond, detail):
            raise BagFail(f"{name} 未通过：{detail}")

    def note(self, bag: str, text: str) -> None:
        self.bags[bag]["notes"].append(text)
        print(f"    · {text}")

    def add_client(self, bag: str, client: "Client") -> None:
        self.clients[bag].append(client)

    def finish_bag(self, bag: str, error: str | None = None) -> None:
        b = self.bags[bag]
        b["error"] = error
        for cli in self.clients.get(bag, []):
            b["traffic"].extend(cli.traffic)
        failed = [c for c in b["checks"] if not c["ok"]]
        b["status"] = "ERROR" if error else ("FAIL" if failed else "PASS")
        print(f"  == {b['title']} => {b['status']} "
              f"({len(b['checks']) - len(failed)}/{len(b['checks'])} checks)")

    @property
    def total_failed(self) -> int:
        return sum(1 for b in self.bags.values() for c in b["checks"] if not c["ok"])

    @property
    def bag_errors(self) -> int:
        return sum(1 for b in self.bags.values() if b["error"])

    def write_reports(self, elapsed: float) -> Path:
        self.records_dir.mkdir(parents=True, exist_ok=True)
        result = {
            "suite": "telemridge-truth-source-duipai",
            "started_at": self.started.isoformat(timespec="seconds"),
            "finished_at": datetime.now().isoformat(timespec="seconds"),
            "elapsed_sec": round(elapsed, 2),
            "mode": self.mode,
            "servers": self.servers,
            "total_checks": sum(len(b["checks"]) for b in self.bags.values()),
            "failed_checks": self.total_failed,
            "bag_errors": self.bag_errors,
            "bags": list(self.bags.values()),
        }
        result_path = self.records_dir / "duipai-result.json"
        result_path.write_text(json.dumps(result, ensure_ascii=False, indent=2, default=str),
                               encoding="utf-8")
        archive = self.records_dir / f"duipai-evidence-{self.ts}.json"
        archive.write_text(json.dumps(result, ensure_ascii=False, indent=2, default=str),
                           encoding="utf-8")
        for key, _, fname in BAG_META:
            (self.records_dir / fname).write_text(self._bag_markdown(self.bags[key]),
                                                  encoding="utf-8")
        (self.records_dir / "duipai-report.md").write_text(self._summary_markdown(result),
                                                           encoding="utf-8")
        return result_path

    @staticmethod
    def _md_escape(text) -> str:
        s = json.dumps(text, ensure_ascii=False, default=str) if not isinstance(text, str) else text
        return s.replace("|", "\\|").replace("\n", " `↵` ")

    def _bag_markdown(self, b: dict) -> str:
        lines = [
            f"# {b['title']}",
            "",
            f"- 袋键：`{b['key']}`",
            f"- 结论：**{b.get('status', 'RUNNING')}**",
            f"- 检查：{sum(1 for c in b['checks'] if c['ok'])} 通过 / "
            f"{sum(1 for c in b['checks'] if not c['ok'])} 失败",
        ]
        if b.get("error"):
            lines += ["", f"> 袋流程异常中断：`{b['error']}`"]
        if b["notes"]:
            lines += ["", "## 现场说明", ""] + [f"- {n}" for n in b["notes"]]
        lines += ["", "## 断言记录", "",
                  "| 结果 | 断言 | 证据/细节 |", "| --- | --- | --- |"]
        for c in b["checks"]:
            lines.append(f"| {'✅' if c['ok'] else '❌'} | {self._md_escape(c['name'])} "
                         f"| {self._md_escape(c['detail'])} |")
        lines += ["", "## 逐笔 HTTP 报文（请求/响应留痕）", ""]
        if not b["traffic"]:
            lines.append("（无）")
        for i, ex in enumerate(b["traffic"], 1):
            lines += [
                f"### {i}. `{ex['method']} {ex['path']}` → HTTP {ex['status']}（{ex['at']}）",
                "",
                "请求：",
                "```json",
                json.dumps(ex.get("request"), ensure_ascii=False, indent=2, default=str) or "null",
                "```",
                "响应（节选，完整见 duipai-result.json）：",
                "```json",
                self._clip(ex.get("response")),
                "```",
                "",
            ]
        lines += ["---", f"生成时间：{datetime.now().isoformat(timespec='seconds')}", ""]
        return "\n".join(lines)

    @staticmethod
    def _clip(value, limit: int = 2400) -> str:
        s = json.dumps(value, ensure_ascii=False, indent=2, default=str)
        if len(s) <= limit:
            return s
        return s[:limit] + f"\n...[截断，共 {len(s)} 字符；完整内容见 duipai-result.json]"

    def _summary_markdown(self, result: dict) -> str:
        lines = [
            "# 遥测脊「入缓真源听法」六袋对拍总报告",
            "",
            f"- 运行时间：{result['started_at']} → {result['finished_at']}（{result['elapsed_sec']}s）",
            f"- 模式：`{result['mode']}`",
            f"- 检查合计：{result['total_checks']}；失败：{result['failed_checks']}；袋异常：{result['bag_errors']}",
            "",
            "## 实例",
            "",
        ]
        for s in result["servers"]:
            lines.append(f"- {s['name']}：`{s['base']}` DB=`{s['db']}` Python=`{s['python']}`")
        lines += ["", "## 六袋结论", "",
                  "| 记录文件 | 场景 | 结论 | 通过/失败 |", "| --- | --- | --- | --- |"]
        for b in result["bags"]:
            p = sum(1 for c in b["checks"] if c["ok"])
            f = sum(1 for c in b["checks"] if not c["ok"])
            lines.append(f"| [{b['file']}](./{b['file']}) | {b['title']} | "
                         f"**{b.get('status','RUNNING')}** | {p}/{f} |")
        lines += [
            "",
            "## 题面条款 → 记录索引",
            "",
            "- 策略页新增「入缓真源听法」切换（两档持久化）：00 前置 + 01/05/06。",
            "- 同一打架场切档后对读癸成败必须相反、第二笔跟同一真源：01。",
            "- 两种相反朝向（软下投影挡 / 硬上投影放）都要能在页面造出来：01。",
            "- 齐读10甲独立袋、两侧一致、两档不打架：02。",
            "- 对读半10 失败留「进行中」、读面回到改前：03。",
            "- 连看三帧真源不改口：04。",
            "- 重新打开（杀进程同库重启）切换/原文/深度/水位/回执仍跟它：05。",
            "- 名册切乙端再回甲，成败不改口、关系仍跟选定真源：06。",
            "- 乙端夹具不被甲的打架改写：01 埋点、06 复核。",
            "- 五面同改（后端裁决/策略页切换/对读脊原文/水位读深度/入缓条回执台账）："
            "前端构建物 testid 检查见 00；后端报文见各袋。",
            "",
            "机器可读全量证据：`records/duipai-result.json`；",
            "带时间戳归档：`records/duipai-evidence-*.json`。",
            "",
        ]
        return "\n".join(lines)


# ---------------------------------------------------------------------------
# HTTP 客户端（中文路径自动 quote）
# ---------------------------------------------------------------------------

class Client:
    def __init__(self, base_url: str, timeout: float = 20.0):
        self.base = base_url.rstrip("/")
        self.timeout = timeout
        self.traffic: list[dict] = []

    def call(self, method: str, path: str, body=None) -> tuple[int, object]:
        url = self.base + API_PREFIX + urllib.parse.quote(path, safe="/?=&")
        data = None
        headers = {"Accept": "application/json"}
        if body is not None:
            data = json.dumps(body, ensure_ascii=False).encode("utf-8")
            headers["Content-Type"] = "application/json; charset=utf-8"
        req = urllib.request.Request(url, data=data, headers=headers, method=method)
        status = 0
        raw = ""
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                status = resp.status
                raw = resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            status = e.code
            raw = e.read().decode("utf-8", errors="replace")
        except (urllib.error.URLError, OSError) as e:
            self.traffic.append({"at": datetime.now().isoformat(timespec="seconds"),
                                 "method": method, "path": path, "request": body,
                                 "status": 0, "response": f"TRANSPORT-ERROR: {e!r}"})
            raise BagFail(f"无法连接 {url}：{e!r}")
        try:
            parsed = json.loads(raw) if raw else None
        except json.JSONDecodeError:
            parsed = raw
        self.traffic.append({"at": datetime.now().isoformat(timespec="seconds"),
                             "method": method, "path": path, "request": body,
                             "status": status, "response": parsed})
        return status, parsed

    def get(self, path: str):
        return self.call("GET", path)

    def post(self, path: str, body=None):
        return self.call("POST", path, body if body is not None else {})


def api_ok(cli: Client, rec: Recorder, bag: str, method: str, path: str,
           body=None, what: str = ""):
    status, data = cli.call(method, path, body)
    label = what or f"{method} {path}"
    rec.require(bag, f"{label} → HTTP 200", status == 200,
                f"status={status} body={str(data)[:400]}")
    return data


# ---------------------------------------------------------------------------
# 后端实例管理（自 spawn uvicorn + 全新 DB）
# ---------------------------------------------------------------------------

def free_port() -> int:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def discover_python(explicit: str | None) -> str:
    candidates = []
    if explicit:
        candidates.append(explicit)
    env_py = os.environ.get("DUIPAI_SERVER_PYTHON")
    if env_py:
        candidates.append(env_py)
    candidates += ["/tmp/venv/bin/python", sys.executable, "python3", "python"]
    for py in candidates:
        if not py:
            continue
        try:
            r = subprocess.run([py, "-c", "import fastapi, uvicorn"],
                               capture_output=True, text=True, timeout=20)
            if r.returncode == 0:
                return py
        except (OSError, subprocess.SubprocessError):
            continue
    # 兜底：返回 sys.executable，让启动日志暴露真实缺失
    return sys.executable


def wait_health(base: str, proc: subprocess.Popen, log_path: Path, timeout: float = 45.0) -> None:
    deadline = time.time() + timeout
    last_err = ""
    while time.time() < deadline:
        if proc.poll() is not None:
            tail = ""
            try:
                tail = log_path.read_text(errors="replace")[-2000:]
            except OSError:
                pass
            raise BagFail(f"后端进程提前退出 rc={proc.returncode}\n{tail}")
        try:
            health_url = base + API_PREFIX + "/" + urllib.parse.quote("健康")
            with urllib.request.urlopen(health_url, timeout=3) as resp:
                if resp.status == 200 and b'"ok":true' in resp.read():
                    return
        except (urllib.error.URLError, OSError) as e:
            last_err = repr(e)
        time.sleep(0.4)
    tail = ""
    try:
        tail = log_path.read_text(errors="replace")[-2000:]
    except OSError:
        pass
    raise BagFail(f"后端健康等待超时（{last_err}）。日志尾部：\n{tail}")


class Rig:
    """一个自管的 uvicorn 实例。restart() 用同一 DB 文件杀进程再起，模拟重新打开。"""

    def __init__(self, name: str, db_path: Path, port: int, python_exe: str, log_path: Path):
        self.name = name
        self.db_path = db_path
        self.port = port
        self.python_exe = python_exe
        self.log_path = log_path
        self.proc: subprocess.Popen | None = None
        self.log_fh = None

    @property
    def base(self) -> str:
        return f"http://127.0.0.1:{self.port}"

    def start(self) -> None:
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        env = os.environ.copy()
        env["TELEMRIDGE_DB"] = str(self.db_path)
        self.log_fh = self.log_path.open("ab")
        self.proc = subprocess.Popen(
            [self.python_exe, "-m", "uvicorn", "app.main:app",
             "--host", "127.0.0.1", "--port", str(self.port)],
            cwd=str(BACKEND_DIR), env=env,
            stdout=self.log_fh, stderr=subprocess.STDOUT,
            stdin=subprocess.DEVNULL,
        )
        wait_health(self.base, self.proc, self.log_path)

    def stop(self) -> None:
        if self.proc is not None and self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=10)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                try:
                    self.proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    pass
        if self.log_fh is not None:
            try:
                self.log_fh.close()
            except OSError:
                pass
            self.log_fh = None
        self.proc = None

    def restart(self) -> None:
        self.stop()
        time.sleep(0.6)
        self.start()

    def log_has_traceback(self) -> bool:
        try:
            return "Traceback (most recent call last)" in self.log_path.read_text(errors="replace")
        except OSError:
            return False


# ---------------------------------------------------------------------------
# 场景共用小工具
# ---------------------------------------------------------------------------

def core_truth(t: dict) -> tuple:
    pv = t.get("projection_verdict") or {}
    mv = t.get("measured_verdict") or {}
    return (
        t.get("truth_source"), t.get("depth"), t.get("soft_water"), t.get("hard_water"),
        t.get("conflict"), pv.get("phrase"), pv.get("block"), pv.get("pinned"), pv.get("basis"),
        mv.get("phrase"), mv.get("block"), mv.get("state"),
    )


def proj_prefix(text: str) -> str:
    """投影原文中随最近回执变化的尾部去掉，比较裁决主体是否回到改前。"""
    return str(text).split(";最近对读回执=", 1)[0]


def find_buffer_row(rows: list, payload: str | None = None, device_id: int | None = None):
    for r in rows:
        if payload is not None and r.get("payload") != payload:
            continue
        if device_id is not None and r.get("device_id") != device_id:
            continue
        return r
    return None


def raise_depth_to_hard(rec: Recorder, bag: str, cli: Client, hard: int,
                        tag_prefix: str, max_writes: int = 80) -> tuple[int, int, list[int]]:
    """在实测档下逐笔真实入缓把深度抬到硬水位（不能用改策略说明冒充改深度）。"""
    trajectory: list[int] = []
    writes = 0
    for i in range(max_writes):
        _, w = cli.get("/水位读")
        rec.require(bag, f"抬深循环#{i} 水位读 200", isinstance(w, dict) and "depth" in w, str(w)[:200])
        d = int(w["depth"])
        trajectory.append(d)
        if d >= hard:
            return d, writes, trajectory
        r = api_ok(cli, rec, bag, "POST", "/入缓条",
                   {"device_id": 1, "payload": f"{tag_prefix}-{i:02d}-深{d}"},
                   what=f"抬深写入 #{writes + 1}（d={d}<硬{hard}，实测档应放行）")
        rec.require(bag, f"抬深写入 #{writes + 1} 被实测档放行", r.get("ok") is True,
                    f"resp={json.dumps(r, ensure_ascii=False)[:300]}")
        writes += 1
    raise BagFail(f"抬深 {max_writes} 笔后仍未达到硬水位 {hard}；轨迹={trajectory}")


def assert_receipt_shape(rec: Recorder, bag: str, r: dict, *, source: str, ok: bool,
                         status: str, pv_phrase: str, mv_phrase: str,
                         depth_before: int, depth_after: int, conflict: bool) -> None:
    rec.require(bag, "回执 ok 与预期一致", bool(r.get("ok")) is ok,
                f"got ok={r.get('ok')} status={r.get('status')}")
    rec.require(bag, f"回执状态={status}", r.get("status") == status, f"got {r.get('status')}")
    rec.require(bag, f"回执真源档={source}", r.get("truth_source") == source,
                f"got {r.get('truth_source')}")
    rec.require(bag, "回执带 truth_verdict_id 留痕", isinstance(r.get("truth_verdict_id"), int),
                f"got {r.get('truth_verdict_id')!r}")
    pv = r.get("projection_verdict") or {}
    mv = r.get("measured_verdict") or {}
    rec.require(bag, f"回执投影结论={pv_phrase}", pv.get("phrase") == pv_phrase,
                f"got {pv.get('phrase')}")
    rec.require(bag, f"回执实测结论={mv_phrase}", mv.get("phrase") == mv_phrase,
                f"got {mv.get('phrase')}")
    rec.require(bag, "回执打架标记与现场一致", bool(r.get("conflict")) is conflict,
                f"got conflict={r.get('conflict')}")
    rec.require(bag, "回执深度前后值正确",
                r.get("depth_before") == depth_before and r.get("depth_after") == depth_after,
                f"got {r.get('depth_before')}->{r.get('depth_after')}, "
                f"expect {depth_before}->{depth_after}")


# ---------------------------------------------------------------------------
# 袋 00：前置条件 + 契约探测 + 前端构建物标记
# ---------------------------------------------------------------------------

def bag_preflight(rec: Recorder, rig: Rig, cli: Client) -> None:
    bag = "00-preflight"
    _, health = cli.get("/健康")
    rec.require(bag, "/api/健康 可达", isinstance(health, dict) and health.get("ok") is True,
                str(health)[:200])

    _, verify = cli.get("/对读脊")
    proj_row = verify.get("projection") if isinstance(verify, dict) else None
    proj_text = (proj_row or {}).get("projection") or ""
    rec.require(bag, "前置：对读脊存在投影原文（非空）",
                isinstance(proj_text, str) and len(proj_text.strip()) > 20,
                f"projection={proj_text[:120]!r}")
    rec.note(bag, f"投影原文样例：{proj_text[:180]}")

    _, water = cli.get("/水位读")
    rec.require(bag, "前置：水位读存在实测深度 depth（整数）",
                isinstance(water, dict) and isinstance(water.get("depth"), int),
                str(water)[:200])
    rec.require(bag, "前置：水位读带软硬水位",
               isinstance(water.get("soft_water"), int) and isinstance(water.get("hard_water"), int),
               f"soft={water.get('soft_water')} hard={water.get('hard_water')}")

    _, policy = cli.get("/策略页")
    rec.require(bag, "前置：策略页暴露 truth_source",
                isinstance(policy, dict) and policy.get("truth_source") in (CANON_PROJ, CANON_MEAS),
                f"truth_source={policy.get('truth_source')!r}")

    # 非法真源档必须 400 且不得改状态。
    st, bad = cli.post("/入缓真源", {"truth_source": "__不存在的真源档__"})
    rec.check(bag, "非法真源档返回 HTTP 400", st == 400, f"status={st} body={str(bad)[:200]}")
    _, policy2 = cli.get("/策略页")
    rec.check(bag, "非法档位被拒后当前真源不变",
              policy2.get("truth_source") == policy.get("truth_source"),
              f"before={policy.get('truth_source')} after={policy2.get('truth_source')}")

    st, bad_call = cli.post("/对读脊/投影裁决", {"verdict": "__不是结论__"})
    rec.check(bag, "非法投影裁决返回 HTTP 400", st == 400,
              f"status={st} body={str(bad_call)[:200]}")

    # 别名宽容契约（与既有对读方命名兼容）：发短别名「投影」应归一到规范档，随后复位。
    st, alias_state = cli.post("/入缓真源", {"truth_source": "投影"})
    rec.check(bag, "别名「投影」归一为 策略投影", st == 200 and alias_state.get("truth_source") == CANON_PROJ,
              f"status={st} state={str(alias_state)[:200]}")
    cli.post("/入缓真源", {"truth_source": CANON_MEAS})

    # 前端构建物必须携带本次五个新契约 testid（证明页面确实改了并可构建）。
    js_files = sorted(FRONTEND_DIST.glob("assets/index-*.js")) if FRONTEND_DIST.exists() else []
    if not js_files:
        rec.check(bag, "前端构建物存在（dist/assets/index-*.js）", False,
                  f"未找到 {FRONTEND_DIST}；请先在 frontend 执行 npm run build")
    else:
        bundle = js_files[0].read_text(encoding="utf-8", errors="replace")
        tokens = ["truth-source-select", "truth-source-marker", "proj-call-select",
                  "water-truth-source", "water-meas-verdict", "ingest-receipt",
                  "conflict-flag", "last-receipt"]
        for tok in tokens:
            rec.check(bag, f"构建 bundle 含契约标记 data-testid={tok}", tok in bundle,
                      f"{js_files[0].name}")
        css_files = sorted(FRONTEND_DIST.glob("assets/index-*.css"))
        css_text = css_files[0].read_text(encoding="utf-8", errors="replace") if css_files else ""
        for cls in ["source-banner", "verdict-card", "conflict-banner", "receipt-card",
                    "truth-explain"]:
            rec.check(bag, f"构建 CSS 含新样式类 .{cls}", cls in css_text,
                      css_files[0].name if css_files else "无 CSS")


# ---------------------------------------------------------------------------
# 袋 01：主袋对读癸（实例 A）
# ---------------------------------------------------------------------------

def bag_main(rec: Recorder, rig: Rig, cli: Client) -> None:
    bag = "01-main-bag"

    # —— 先埋脊端乙夹具（独立端、独立载荷），全程只旁读。 ——
    yi = api_ok(cli, rec, bag, "POST", "/入缓条",
                {"device_id": 2, "payload": YI_FIXTURE_PAYLOAD}, what="埋脊端乙夹具")
    rec.require(bag, "乙夹具首笔入缓成功（初始深度 5<软20，实测档放行）", yi.get("ok") is True,
                str(yi)[:300])
    _, rows = cli.get("/入缓条")
    yi_row = find_buffer_row(rows, payload=YI_FIXTURE_PAYLOAD, device_id=2)
    rec.require(bag, "乙夹具行落在入缓条（id/seq/状态可核）", yi_row is not None,
                "未找到乙夹具行")
    yi_snapshot = {k: yi_row[k] for k in ("id", "device_id", "seq", "payload", "status")}
    rec.note(bag, f"乙夹具快照：{yi_snapshot}")

    # —— 固定可核水位：软20 / 硬30 / 上限40 / 丢弃；真源先置实测。 ——
    pol = api_ok(cli, rec, bag, "POST", "/策略页", {
        "buffer_cap": 40, "soft_water": 20, "hard_water": 30,
        "truth_source": CANON_MEAS, "backpressure": "丢弃",
        "downsample_n": 3, "replay_window_sec": 120, "frozen": "否",
    }, what="配置主袋水位与背压")
    rec.require(bag, "策略页回读软=20/硬=30/上限=40",
                pol.get("soft_water") == 20 and pol.get("hard_water") == 30
                and pol.get("buffer_cap") == 40,
                f"soft={pol.get('soft_water')} hard={pol.get('hard_water')} cap={pol.get('buffer_cap')}")
    rec.require(bag, "策略页回读真源=水位实测", pol.get("truth_source") == CANON_MEAS,
                str(pol.get("truth_source")))

    # —— 页面上造打架朝向一：深度 6（种子5+乙夹具1）已回软下，投影手拨高压须挡。 ——
    call = api_ok(cli, rec, bag, "POST", "/对读脊/投影裁决",
                  {"verdict": PROJ_BLOCK}, what="对读脊拨定投影=高压须挡（页面造打架）")
    rec.require(bag, "拨档后投影结论=高压须挡且 pinned",
                call["projection_verdict"]["phrase"] == PROJ_BLOCK
                and call["projection_verdict"]["block"] is True
                and call["projection_verdict"]["pinned"] is True,
                json.dumps(call.get("projection_verdict"), ensure_ascii=False))
    rec.require(bag, "现场为真打架 conflict=true（投影挡 vs 实测放）", call.get("conflict") is True,
                f"conflict={call.get('conflict')}")
    rec.require(bag, "实测侧判 实测可入 / 深度已回软水位之下",
                call["measured_verdict"]["phrase"] == MEAS_ALLOW
                and call["measured_verdict"]["state"] == "深度已回软水位之下"
                and call["depth"] == 6,
                json.dumps(call.get("measured_verdict"), ensure_ascii=False))

    # 同一次刷新五件事同屏可核。
    _, v = cli.get("/对读脊")
    ptext = v["projection"]["projection"]
    t = v["truth"]
    for token in ("深度=6/40", "软=20", "硬=30", f"真源听法={CANON_MEAS}(实测)",
                  f"投影裁决={PROJ_BLOCK}[手拨标定]", f"实测裁决={MEAS_ALLOW}[深度已回软水位之下]",
                  "打架=是"):
        rec.check(bag, f"同刷投影原文含「{token}」", token in ptext, ptext[:300])
    rec.require(bag, "同刷 bundle 含 last_truth_verdict 键",
               "last_truth_verdict" in v and "watermark" in v and "truth" in v,
               str(list(v.keys())))

    # —— 切到投影档：主袋第 1 笔必须被投影挡，实测再低也不得翻案。 ——
    sw = api_ok(cli, rec, bag, "POST", "/入缓真源", {"truth_source": CANON_PROJ},
                what="主袋切档→策略投影")
    rec.require(bag, "切换接口回读真源=策略投影", sw.get("truth_source") == CANON_PROJ,
                str(sw.get("truth_source")))

    r1 = api_ok(cli, rec, bag, "POST", "/入缓条",
                {"device_id": 1, "payload": MAIN_P1}, what="主袋对读癸 第1笔（投影档·打架）")
    assert_receipt_shape(rec, bag, r1, source=CANON_PROJ, ok=False, status="投影拦截",
                         pv_phrase=PROJ_BLOCK, mv_phrase=MEAS_ALLOW,
                         depth_before=6, depth_after=6, conflict=True)
    _, v2 = cli.get("/对读脊")
    last = v2.get("last_truth_verdict") or {}
    rec.require(bag, "对读脊最近回执=主袋第1笔且为挡住",
                last.get("payload") == MAIN_P1 and last.get("ok") == 0
                and last.get("truth_source") == CANON_PROJ
                and last.get("id") == r1.get("truth_verdict_id"),
                f"last={json.dumps(last, ensure_ascii=False)[:300]}")
    _, wm = cli.get("/水位读")
    rec.require(bag, "被挡后水位读实测深度仍为 6（未写入）", wm.get("depth") == 6,
                f"depth={wm.get('depth')}")
    _, rows = cli.get("/入缓条")
    rec.require(bag, "被挡笔不写 buffer_rows", find_buffer_row(rows, payload=MAIN_P1) is None,
                "入缓条出现了被挡载荷")

    # —— 紧跟着的第二笔对读癸：仍跟同一真源（投影），同样挡。 ——
    r2 = api_ok(cli, rec, bag, "POST", "/入缓条",
                {"device_id": 1, "payload": MAIN_P2}, what="主袋对读癸 第2笔（连续·同档）")
    assert_receipt_shape(rec, bag, r2, source=CANON_PROJ, ok=False, status="投影拦截",
                         pv_phrase=PROJ_BLOCK, mv_phrase=MEAS_ALLOW,
                         depth_before=6, depth_after=6, conflict=True)
    rec.require(bag, "两笔回执台账 id 不同（各留痕）",
                r1.get("truth_verdict_id") != r2.get("truth_verdict_id"),
                f"{r1.get('truth_verdict_id')} vs {r2.get('truth_verdict_id')}")
    _, rcpts = cli.get("/入缓真源/回执")
    top2 = rcpts[:2]
    rec.require(bag, "回执台账前两条依次为第2笔/第1笔",
                len(top2) == 2 and top2[0].get("payload") == MAIN_P2
                and top2[1].get("payload") == MAIN_P1,
                json.dumps([(r.get("payload"), r.get("id")) for r in top2], ensure_ascii=False))
    for row in top2:
        rec.require(bag, f"台账行 {row.get('payload')}：挡/投影档/打架",
                    row.get("ok") == 0 and row.get("truth_source") == CANON_PROJ
                    and row.get("chosen") == SHORT_PROJ and row.get("conflict") == 1
                    and row.get("proj_conclusion") == PROJ_BLOCK
                    and row.get("measured_conclusion") == MEAS_ALLOW,
                    json.dumps(row, ensure_ascii=False)[:300])

    # —— 同一场打架切到实测档：成败必须相反（这一笔放行，深度 6→7）。 ——
    sw2 = api_ok(cli, rec, bag, "POST", "/入缓真源", {"truth_source": CANON_MEAS},
                 what="同场打架切档→水位实测")
    rec.require(bag, "切档后两侧结论原封不动（只是真源档换了）",
                sw2["projection_verdict"]["phrase"] == PROJ_BLOCK
                and sw2["measured_verdict"]["phrase"] == MEAS_ALLOW
                and sw2.get("conflict") is True and sw2.get("depth") == 6,
                json.dumps({k: sw2.get(k) for k in ("depth", "conflict")}, ensure_ascii=False))
    r3 = api_ok(cli, rec, bag, "POST", "/入缓条",
                {"device_id": 1, "payload": MAIN_SWITCH_MEAS},
                what="同场打架·实测档下一笔（必须与投影档相反→通过）")
    assert_receipt_shape(rec, bag, r3, source=CANON_MEAS, ok=True, status="在缓",
                         pv_phrase=PROJ_BLOCK, mv_phrase=MEAS_ALLOW,
                         depth_before=6, depth_after=7, conflict=True)

    # —— 再拨回投影档：投影仍高压，下一笔重新被挡（证明裁决随开关走，不跟旧档）。 ——
    api_ok(cli, rec, bag, "POST", "/入缓真源", {"truth_source": CANON_PROJ},
           what="拨回策略投影")
    r4 = api_ok(cli, rec, bag, "POST", "/入缓条",
                {"device_id": 1, "payload": MAIN_BACK_PROJ},
                what="拨回投影后对读癸（必须重新挡住）")
    assert_receipt_shape(rec, bag, r4, source=CANON_PROJ, ok=False, status="投影拦截",
                         pv_phrase=PROJ_BLOCK, mv_phrase=MEAS_ALLOW,
                         depth_before=7, depth_after=7, conflict=True)

    # —— 反向朝向：把真实深度抬到硬水位之上（≥30），投影拨成宽松可入。 ——
    api_ok(cli, rec, bag, "POST", "/对读脊/投影裁决", {"verdict": PROJ_ALLOW},
           what="投影改拨宽松可入（构造反向打架）")
    api_ok(cli, rec, bag, "POST", "/入缓真源", {"truth_source": CANON_MEAS},
           what="抬深前先置实测档（真实写入才涨深度）")
    depth_hard, writes, traj = raise_depth_to_hard(
        rec, bag, cli, hard=30, tag_prefix=RAISE_PREFIX)
    rec.note(bag, f"抬深轨迹：{traj}；真实写入 {writes} 笔后深度={depth_hard}")
    rec.require(bag, "抬深后深度恰在硬水位 30（深度由真实入缓写入改变）",
                depth_hard == 30 and writes == 23,
                f"depth={depth_hard} writes={writes} traj={traj}")

    _, vh = cli.get("/对读脊")
    th = vh["truth"]
    rec.require(bag, "反向打架现场：实测=实测须挡/深度已过硬",
                th["measured_verdict"]["phrase"] == MEAS_BLOCK
                and th["measured_verdict"]["state"] == "深度已过硬水位"
                and th["measured_verdict"]["block"] is True and th["depth"] == 30,
                json.dumps(th["measured_verdict"], ensure_ascii=False))
    rec.require(bag, "反向打架现场：投影=宽松可入（手拨）且 conflict=true",
                th["projection_verdict"]["phrase"] == PROJ_ALLOW
                and th["projection_verdict"]["block"] is False
                and th["projection_verdict"]["pinned"] is True
                and th.get("conflict") is True,
                json.dumps(th["projection_verdict"], ensure_ascii=False))
    rec.check(bag, "反向打架投影原文含「打架=是」与两侧短语",
              "打架=是" in vh["projection"]["projection"]
              and PROJ_ALLOW in vh["projection"]["projection"]
              and MEAS_BLOCK in vh["projection"]["projection"],
              vh["projection"]["projection"][:300])

    # 实测档 + 硬上 + 丢弃：必须挡，深度不变。
    rh1 = api_ok(cli, rec, bag, "POST", "/入缓条",
                 {"device_id": 1, "payload": HIGH_MEAS_BLOCK},
                 what="反向朝向·实测档硬挡笔")
    assert_receipt_shape(rec, bag, rh1, source=CANON_MEAS, ok=False, status="丢弃",
                         pv_phrase=PROJ_ALLOW, mv_phrase=MEAS_BLOCK,
                         depth_before=30, depth_after=30, conflict=True)

    # 切投影档：投影宽松可入，哪怕深度已过硬也必须放行（30→31）。
    api_ok(cli, rec, bag, "POST", "/入缓真源", {"truth_source": CANON_PROJ},
           what="反向朝向切→投影档")
    rh2 = api_ok(cli, rec, bag, "POST", "/入缓条",
                 {"device_id": 1, "payload": HIGH_PROJ_ADMIT},
                 what="反向朝向·投影档放行笔（硬上也放）")
    assert_receipt_shape(rec, bag, rh2, source=CANON_PROJ, ok=True, status="在缓",
                         pv_phrase=PROJ_ALLOW, mv_phrase=MEAS_BLOCK,
                         depth_before=30, depth_after=31, conflict=True)

    # 再回实测档：硬上仍挡（31 不变），证明两朝向的切档翻转都成立。
    api_ok(cli, rec, bag, "POST", "/入缓真源", {"truth_source": CANON_MEAS},
           what="反向朝向再回实测档")
    rh3 = api_ok(cli, rec, bag, "POST", "/入缓条",
                 {"device_id": 1, "payload": HIGH_MEAS_BLOCK2},
                 what="反向朝向·实测再挡笔")
    assert_receipt_shape(rec, bag, rh3, source=CANON_MEAS, ok=False, status="丢弃",
                         pv_phrase=PROJ_ALLOW, mv_phrase=MEAS_BLOCK,
                         depth_before=31, depth_after=31, conflict=True)

    # —— 乙夹具最终复核：id/seq/payload/status 与埋点快照完全一致，乙端只有这一行。 ——
    _, rows_end = cli.get("/入缓条")
    yi_end = find_buffer_row(rows_end, payload=YI_FIXTURE_PAYLOAD, device_id=2)
    rec.require(bag, "脊端乙夹具未被甲这次打架改写（行仍在且字段一致）",
                yi_end is not None and all(yi_end[k] == yi_snapshot[k] for k in yi_snapshot),
                f"snapshot={yi_snapshot} end={ {k: yi_end.get(k) for k in yi_snapshot} if yi_end else None }")
    yi_rows = [r for r in rows_end if r.get("device_id") == 2]
    rec.require(bag, "脊端乙在入缓条中始终只有夹具这一行",
                len(yi_rows) == 1 and yi_rows[0]["payload"] == YI_FIXTURE_PAYLOAD,
                f"乙端行数={len(yi_rows)}")
    _, roster = cli.get("/端名册")
    rec.require(bag, "端名册仍有脊端甲/脊端乙两端",
                {d.get("name") for d in roster} >= {"脊端甲", "脊端乙"},
                json.dumps([(d.get("id"), d.get("name"), d.get("online")) for d in roster],
                           ensure_ascii=False))


# ---------------------------------------------------------------------------
# 袋 02：齐读10甲（独立实例 B + 独立库）
# ---------------------------------------------------------------------------

def bag_qidu(rec: Recorder, rig: Rig, cli: Client) -> None:
    bag = "02-qidu-10jia"
    # 独立实例的全新库：种子深度 5，策略默认实测 20/30。显式钉成同一组水位并解除投影手拨。
    api_ok(cli, rec, bag, "POST", "/策略页", {
        "buffer_cap": 40, "soft_water": 20, "hard_water": 30,
        "truth_source": CANON_MEAS, "backpressure": "丢弃",
        "downsample_n": 3, "replay_window_sec": 120, "frozen": "否",
    }, what="齐读袋固定水位")
    auto = api_ok(cli, rec, bag, "POST", "/对读脊/投影裁决", {"verdict": "自动"},
                  what="齐读袋投影恢复自动（不制造打架）")
    rec.require(bag, "齐读低深现场两侧一致（均放，conflict=false）",
                auto.get("conflict") is False
                and auto["projection_verdict"]["phrase"] == PROJ_ALLOW
                and auto["projection_verdict"]["pinned"] is False
                and auto["measured_verdict"]["phrase"] == MEAS_ALLOW
                and auto["depth"] == 5,
                json.dumps({k: auto.get(k) for k in ("depth", "conflict")}, ensure_ascii=False)
                + " pv=" + auto["projection_verdict"]["phrase"]
                + " mv=" + auto["measured_verdict"]["phrase"])

    # 低深一致态：实测档入缓 → 通过。
    q1 = api_ok(cli, rec, bag, "POST", "/入缓条",
                {"device_id": 1, "payload": QIDU_LOW_MEAS}, what="齐读·低深·实测档")
    assert_receipt_shape(rec, bag, q1, source=CANON_MEAS, ok=True, status="在缓",
                         pv_phrase=PROJ_ALLOW, mv_phrase=MEAS_ALLOW,
                         depth_before=5, depth_after=6, conflict=False)

    # 同一致态切投影档（自动投影在 d=6<hard30 仍为宽松可入）：也必须通过，不得无故打架。
    api_ok(cli, rec, bag, "POST", "/入缓真源", {"truth_source": CANON_PROJ},
           what="齐读低深切投影档")
    q2 = api_ok(cli, rec, bag, "POST", "/入缓条",
                {"device_id": 1, "payload": QIDU_LOW_PROJ}, what="齐读·低深·投影档")
    assert_receipt_shape(rec, bag, q2, source=CANON_PROJ, ok=True, status="在缓",
                         pv_phrase=PROJ_ALLOW, mv_phrase=MEAS_ALLOW,
                         depth_before=6, depth_after=7, conflict=False)

    # 真实抬深到硬上（保持投影自动），制造两侧一致的高压态。
    api_ok(cli, rec, bag, "POST", "/入缓真源", {"truth_source": CANON_MEAS},
           what="齐读抬深置实测档")
    depth_hard, writes, traj = raise_depth_to_hard(
        rec, bag, cli, hard=30, tag_prefix=QIDU_RAISE_PREFIX)
    rec.note(bag, f"齐读抬深轨迹末段：{traj[-5:]}；写入 {writes} 笔 → 深度 {depth_hard}")
    rec.require(bag, "齐读抬深到 30", depth_hard == 30, f"depth={depth_hard} writes={writes}")

    _, vh = cli.get("/对读脊")
    th = vh["truth"]
    rec.require(bag, "齐读高压现场两侧一致（投影自动高压须挡 == 实测须挡，conflict=false）",
                th.get("conflict") is False
                and th["projection_verdict"]["phrase"] == PROJ_BLOCK
                and th["projection_verdict"]["pinned"] is False
                and th["measured_verdict"]["phrase"] == MEAS_BLOCK
                and th["depth"] == 30,
                json.dumps({"conflict": th.get("conflict"),
                            "pv": th["projection_verdict"]["phrase"],
                            "mv": th["measured_verdict"]["phrase"]}, ensure_ascii=False))
    rec.check(bag, "齐读投影原文写明 打架=否", "打架=否" in vh["projection"]["projection"],
              vh["projection"]["projection"][:300])

    # 高压一致态：实测档 → 硬丢弃挡住。
    q3 = api_ok(cli, rec, bag, "POST", "/入缓条",
                {"device_id": 1, "payload": QIDU_HIGH_MEAS}, what="齐读·高深·实测档一致挡")
    assert_receipt_shape(rec, bag, q3, source=CANON_MEAS, ok=False, status="丢弃",
                         pv_phrase=PROJ_BLOCK, mv_phrase=MEAS_BLOCK,
                         depth_before=30, depth_after=30, conflict=False)

    # 切投影档（自动投影 d=30>=硬30 也是高压须挡）：同样挡住——两档结论相同。
    api_ok(cli, rec, bag, "POST", "/入缓真源", {"truth_source": CANON_PROJ},
           what="齐读高深切投影档")
    q4 = api_ok(cli, rec, bag, "POST", "/入缓条",
                {"device_id": 1, "payload": QIDU_HIGH_PROJ}, what="齐读·高深·投影档一致挡")
    assert_receipt_shape(rec, bag, q4, source=CANON_PROJ, ok=False, status="投影拦截",
                         pv_phrase=PROJ_BLOCK, mv_phrase=MEAS_BLOCK,
                         depth_before=30, depth_after=30, conflict=False)

    # 隔离性：本实例回执台账里不得混入主袋任何载荷；且四个齐命名笔都在、conflict 全 0。
    _, rcpts = cli.get("/入缓真源/回执")
    payloads = [r.get("payload", "") for r in rcpts]
    rec.require(bag, "齐读袋台账不含主袋/半10/切端任何载荷（独立袋）",
                not any(any(tag in p for tag in ("主袋", "对读半10", "切端返回", "乙端夹具"))
                        for p in payloads),
                f"payloads={payloads[:12]}")
    for tag in (QIDU_LOW_MEAS, QIDU_LOW_PROJ, QIDU_HIGH_MEAS, QIDU_HIGH_PROJ):
        hit = next((r for r in rcpts if r.get("payload") == tag), None)
        rec.require(bag, f"齐读四笔留痕且 conflict=0：{tag}",
                    hit is not None and hit.get("conflict") == 0,
                    json.dumps(hit, ensure_ascii=False)[:260] if hit else "未找到")


# ---------------------------------------------------------------------------
# 袋 03：对读半10（实例 A）
# ---------------------------------------------------------------------------

def bag_half(rec: Recorder, rig: Rig, cli: Client) -> None:
    bag = "03-half-10"
    # 承接主袋终态：深度 31≥硬30、投影手拨宽松可入、实测侧硬挡、背压丢弃。
    api_ok(cli, rec, bag, "POST", "/入缓真源", {"truth_source": CANON_MEAS},
           what="半10 置实测档（硬上丢弃场）")
    _, before_v = cli.get("/对读脊")
    before_text = before_v["projection"]["projection"]
    before_core = core_truth(before_v["truth"])
    _, before_wm = cli.get("/水位读")
    before_wm_core = (before_wm.get("depth"), before_wm.get("soft_water"),
                      before_wm.get("hard_water"), before_wm.get("truth_source"),
                      before_wm.get("conflict"))
    _, half_list_before = cli.get("/半缓途")
    rec.note(bag, f"半10 改前核心：{before_core}")
    rec.require(bag, "半10 开场确为硬上实测阻断场（depth=31, mv挡, bp=丢弃）",
                before_core[1] == 31 and before_core[9] == MEAS_BLOCK
                and before_v["truth"].get("backpressure") == "丢弃",
                str(before_core))

    start = api_ok(cli, rec, bag, "POST", "/半缓途/开始",
                   {"device_id": 1, "payload": HALF_PAYLOAD}, what="对读半10 开始（未写完的那一下）")
    half_id = start.get("half_id")
    rec.require(bag, "半缓开始返回 half_id", isinstance(half_id, int), str(start))

    finish = api_ok(cli, rec, bag, "POST", "/半缓途/收口",
                    {"half_id": half_id, "commit": True}, what="对读半10 收口（本笔裁决失败）")
    rec.require(bag, "收口包装响应 ok=true（HTTP 业务包装）", finish.get("ok") is True,
                str(finish)[:300])
    rec.require(bag, "收口返回 half_status=进行中（未写成终态）",
                finish.get("half_status") == "进行中", f"half_status={finish.get('half_status')}")
    admit = finish.get("admit") or {}
    rec.require(bag, "收口内联裁决 ok=false 且为硬丢弃",
                admit.get("ok") is False and admit.get("status") == "丢弃"
                and admit.get("truth_source") == CANON_MEAS,
                json.dumps(admit, ensure_ascii=False)[:400])

    _, half_list = cli.get("/半缓途")
    hrow = next((h for h in half_list if h.get("id") == half_id), None)
    rec.require(bag, "半缓途列表中该单仍为「进行中」（留在未写完的那一下）",
                hrow is not None and hrow.get("status") == "进行中"
                and hrow.get("payload") == HALF_PAYLOAD,
                json.dumps(hrow, ensure_ascii=False)[:300] if hrow else "无此半缓单")

    _, rows = cli.get("/入缓条")
    rec.require(bag, "半10 载荷未写入 buffer_rows（深度改了一半失败）",
               find_buffer_row(rows, payload=HALF_PAYLOAD) is None, "buffer_rows 出现半10载荷")

    _, after_v = cli.get("/对读脊")
    after_text = after_v["projection"]["projection"]
    after_core = core_truth(after_v["truth"])
    _, after_wm = cli.get("/水位读")
    after_wm_core = (after_wm.get("depth"), after_wm.get("soft_water"),
                     after_wm.get("hard_water"), after_wm.get("truth_source"),
                     after_wm.get("conflict"))
    rec.require(bag, "收口后对读脊结构化核心与改前完全一致（真源/深度/水位/两侧裁决/打架）",
                before_core == after_core,
                f"before={before_core}\nafter ={after_core}")
    rec.require(bag, "收口后水位读核心与改前一致", before_wm_core == after_wm_core,
                f"before={before_wm_core} after={after_wm_core}")
    rec.require(bag, "投影原文裁决主体（去掉最近回执尾）与改前逐字一致",
                proj_prefix(before_text) == proj_prefix(after_text),
                f"before_prefix={proj_prefix(before_text)[:300]}\nafter_prefix ={proj_prefix(after_text)[:300]}")
    rec.note(bag, f"改后投影原文：{after_text[:260]}")

    _, rcpts = cli.get("/入缓真源/回执")
    half_receipt = next((r for r in rcpts if r.get("payload") == HALF_PAYLOAD), None)
    rec.require(bag, "半10 失败仍留对读癸回执台账（ok=0/丢弃/深度31→31）",
                half_receipt is not None and half_receipt.get("ok") == 0
                and half_receipt.get("status") == "丢弃"
                and half_receipt.get("depth_before") == 31
                and half_receipt.get("depth_after") == 31,
                json.dumps(half_receipt, ensure_ascii=False)[:300] if half_receipt else "无回执")


# ---------------------------------------------------------------------------
# 袋 04：连看三帧（实例 A）
# ---------------------------------------------------------------------------

def bag_frames(rec: Recorder, rig: Rig, cli: Client) -> None:
    bag = "04-three-frames"
    frames = []
    hashes = []
    for i in range(3):
        _, v = cli.get("/对读脊")
        text = v["projection"]["projection"]
        frames.append({"text": text, "core": core_truth(v["truth"]),
                       "source": v["truth"].get("truth_source")})
        hashes.append(hashlib.sha1(text.encode("utf-8")).hexdigest()[:12])
        rec.note(bag, f"第 {i + 1} 帧：source={frames[-1]['source']} "
                      f"depth={frames[-1]['core'][1]} "
                      f"pv={frames[-1]['core'][5]}[{frames[-1]['core'][8]}] "
                      f"mv={frames[-1]['core'][9]}[{frames[-1]['core'][11]}] "
                      f"sha1={hashes[-1]}")
        if i < 2:
            time.sleep(0.8)
    rec.require(bag, "三帧真源档完全相同（不得帧间改口）",
                len({f["source"] for f in frames}) == 1,
                f"sources={[f['source'] for f in frames]}")
    rec.require(bag, "三帧结构化裁决核心逐帧一致",
                frames[0]["core"] == frames[1]["core"] == frames[2]["core"],
                f"cores={[f['core'] for f in frames]}")
    rec.require(bag, "三帧投影原文逐字一致（无新写入、无状态漂移）",
                frames[0]["text"] == frames[1]["text"] == frames[2]["text"],
                f"hashes={hashes}")
    rec.require(bag, "三帧期间真源仍为水位实测（承接半10袋）",
                frames[0]["source"] == CANON_MEAS, str(frames[0]["source"]))

    # 水位读连看三帧同样稳定。
    wm_cores = []
    for _ in range(3):
        _, w = cli.get("/水位读")
        wm_cores.append((w.get("truth_source"), w.get("depth"), w.get("soft_water"),
                         w.get("hard_water"), w.get("projection_verdict", {}).get("phrase"),
                         w.get("measured_verdict", {}).get("phrase"), w.get("conflict")))
        time.sleep(0.4)
    rec.require(bag, "水位读三帧核心一致", len(set(wm_cores)) == 1, json.dumps(wm_cores, ensure_ascii=False))


# ---------------------------------------------------------------------------
# 袋 05：重新打开（杀进程、同 DB 重启）
# ---------------------------------------------------------------------------

def bag_reopen(rec: Recorder, rig: Rig, cli: Client) -> None:
    bag = "05-reopen"
    _, pol_before = cli.get("/策略页")
    _, v_before = cli.get("/对读脊")
    _, rc_before = cli.get("/入缓真源/回执")
    snap = {
        "truth_source": pol_before.get("truth_source"),
        "soft_water": pol_before.get("soft_water"),
        "hard_water": pol_before.get("hard_water"),
        "buffer_cap": pol_before.get("buffer_cap"),
        "backpressure": pol_before.get("backpressure"),
        "frozen": pol_before.get("frozen"),
        "pv_phrase": v_before["truth"]["projection_verdict"]["phrase"],
        "pv_pinned": v_before["truth"]["projection_verdict"]["pinned"],
        "depth": v_before["truth"]["depth"],
        "conflict": v_before["truth"]["conflict"],
        "receipt_sig": [(r.get("id"), r.get("payload"), r.get("truth_source"), r.get("ok"))
                        for r in rc_before],
    }
    rec.note(bag, f"重开前快照：source={snap['truth_source']} depth={snap['depth']} "
                  f"pv={snap['pv_phrase']}(pinned={snap['pv_pinned']}) 回执数={len(snap['receipt_sig'])}")
    rec.require(bag, "重开前确实存在已持久化的切换档（水位实测）",
                snap["truth_source"] == CANON_MEAS, str(snap["truth_source"]))
    rec.require(bag, "重开前回执台账非空（六袋证据已落库）",
                len(snap["receipt_sig"]) >= 10, f"count={len(snap['receipt_sig'])}")

    rec.note(bag, f"杀进程并以同一 DB 文件重启：{rig.db_path} @ {rig.port}")
    rig.restart()
    cli2 = Client(rig.base)
    rec.add_client(bag, cli2)

    _, pol_after = cli2.get("/策略页")
    _, v_after = cli2.get("/对读脊")
    _, rc_after = cli2.get("/入缓真源/回执")
    rec.require(bag, "重开后入缓真源听法仍在且同档",
                pol_after.get("truth_source") == snap["truth_source"]
                and v_after["truth"]["truth_source"] == snap["truth_source"],
                f"before={snap['truth_source']} after={pol_after.get('truth_source')}")
    rec.require(bag, "重开后软/硬/上限/背压/冻结同值",
                (pol_after.get("soft_water"), pol_after.get("hard_water"),
                 pol_after.get("buffer_cap"), pol_after.get("backpressure"),
                 pol_after.get("frozen"))
                == (snap["soft_water"], snap["hard_water"], snap["buffer_cap"],
                    snap["backpressure"], snap["frozen"]),
                f"before=({snap['soft_water']},{snap['hard_water']},{snap['buffer_cap']},"
                f"{snap['backpressure']},{snap['frozen']}) after="
                f"({pol_after.get('soft_water')},{pol_after.get('hard_water')},"
                f"{pol_after.get('buffer_cap')},{pol_after.get('backpressure')},"
                f"{pol_after.get('frozen')})")
    pv_after = v_after["truth"]["projection_verdict"]
    rec.require(bag, "重开后投影手拨结论仍在（宽松可入 pinned）",
                pv_after.get("phrase") == snap["pv_phrase"]
                and pv_after.get("pinned") == snap["pv_pinned"],
                f"before={snap['pv_phrase']}/{snap['pv_pinned']} after={pv_after.get('phrase')}/{pv_after.get('pinned')}")
    rec.require(bag, "重开后实测深度不变（31）",
                v_after["truth"]["depth"] == snap["depth"] == 31,
                f"before={snap['depth']} after={v_after['truth']['depth']}")
    rec.require(bag, "重开后打架关系仍可核（proj放 vs meas挡）",
                v_after["truth"]["conflict"] == snap["conflict"] is True
                and v_after["truth"]["measured_verdict"]["phrase"] == MEAS_BLOCK,
                json.dumps(v_after["truth"].get("conflict"), ensure_ascii=False))
    sig_after = [(r.get("id"), r.get("payload"), r.get("truth_source"), r.get("ok"))
                for r in rc_after]
    rec.require(bag, "重开后对读癸回执台账逐行保留（id/载荷/真源/成败）",
                sig_after == snap["receipt_sig"],
                f"before_n={len(snap['receipt_sig'])} after_n={len(sig_after)}；"
                f"集合差={set(map(str, snap['receipt_sig'])) ^ set(map(str, sig_after))}")
    ptext_after = v_after["projection"]["projection"]
    rec.check(bag, "重开后投影原文仍含真源/两侧裁决/深度水位",
              all(tok in ptext_after for tok in ("深度=31/40", "软=20", "硬=30",
                                                  f"真源听法={CANON_MEAS}(实测)",
                                                  f"投影裁决={PROJ_ALLOW}[手拨标定]",
                                                  f"实测裁决={MEAS_BLOCK}[深度已过硬水位]")),
              ptext_after[:320])
    rec.check(bag, "重启后的服务日志无 Traceback", not rig.log_has_traceback(),
              "日志中出现 Traceback（见实例日志）")


# ---------------------------------------------------------------------------
# 袋 06：切端返回（名册 → 乙端 → 回甲）
# ---------------------------------------------------------------------------

def bag_roster_switch(rec: Recorder, rig: Rig, cli: Client) -> None:
    bag = "06-switch-roster"
    # 本袋使用重开后的新客户端（cli 是袋编排传入的旧 Client，其 base 相同，仍可用；
    # 但为了让报文归到本袋，直接用传入 cli 即可——HTTP 无状态，重启不影响。）
    _, roster = cli.get("/端名册")
    names = {d.get("id"): d.get("name") for d in roster}
    rec.require(bag, "端名册列出 1=脊端甲、2=脊端乙",
                names.get(1) == "脊端甲" and names.get(2) == "脊端乙",
                json.dumps(names, ensure_ascii=False))

    # —— 切到乙端：只读乙的上下文（入缓条过滤 device=2、断线签、补传窗）。 ——
    _, rows = cli.get("/入缓条")
    yi_before = find_buffer_row(rows, payload=YI_FIXTURE_PAYLOAD, device_id=2)
    rec.require(bag, "切到乙端前看到乙夹具", yi_before is not None, "乙夹具缺失")
    yi_sig = {k: yi_before[k] for k in ("id", "device_id", "seq", "payload", "status")}
    _, disc = cli.get("/断线签")
    yi_disc = next((d for d in disc if d.get("device_id") == 2), None)
    rec.check(bag, "乙端断线签行存在且为在线无积压（since 为空）",
              yi_disc is not None and not yi_disc.get("since"),
              json.dumps(yi_disc, ensure_ascii=False)[:200])
    _, replay = cli.get("/补传窗")
    rec.check(bag, "乙端相关补传窗可读（结构含 pending 列表）",
              isinstance(replay, dict) and "pending" in replay, str(replay)[:160])

    # 端名册切端动作本身只做一次只读式在线核对（不改动乙夹具；不调用乙的离线/补传推送）。
    rec.note(bag, f"乙端旁读快照：{yi_sig}；断线签={json.dumps(yi_disc, ensure_ascii=False)[:120]}")

    # —— 回到甲：先核对策略页与水位读软硬同值，再在当前持久档（实测）下写甲笔。 ——
    _, pol = cli.get("/策略页")
    _, wm = cli.get("/水位读")
    rec.require(bag, "返回甲后策略页与水位读软/硬/上限同值（同一条 policy 行）",
                pol.get("soft_water") == wm.get("soft_water") == 20
                and pol.get("hard_water") == wm.get("hard_water") == 30
                and pol.get("buffer_cap") == wm.get("buffer_cap") == 40,
                f"policy=({pol.get('soft_water')},{pol.get('hard_water')},{pol.get('buffer_cap')}) "
                f"water=({wm.get('soft_water')},{wm.get('hard_water')},{wm.get('buffer_cap')})")
    rec.require(bag, "返回甲后当前真源仍为重开持久的水位实测",
                wm.get("truth_source") == CANON_MEAS and pol.get("truth_source") == CANON_MEAS,
                f"policy={pol.get('truth_source')} water={wm.get('truth_source')}")
    rec.require(bag, "返回甲时深度仍 31、硬上实测阻断场未变",
                wm.get("depth") == 31 and wm.get("measured_verdict", {}).get("phrase") == MEAS_BLOCK,
                f"depth={wm.get('depth')} mv={wm.get('measured_verdict', {}).get('phrase')}")

    r_meas = api_ok(cli, rec, bag, "POST", "/入缓条",
                    {"device_id": 1, "payload": ROSTER_BACK_MEAS},
                    what="切端返回·甲·实测档笔（应与切端前同判：硬挡丢弃）")
    assert_receipt_shape(rec, bag, r_meas, source=CANON_MEAS, ok=False, status="丢弃",
                         pv_phrase=PROJ_ALLOW, mv_phrase=MEAS_BLOCK,
                         depth_before=31, depth_after=31, conflict=True)

    # 切到投影档（投影手拨宽松可入随重启仍在）再写甲笔：成败改口为通过，关系仍跟选定真源。
    api_ok(cli, rec, bag, "POST", "/入缓真源", {"truth_source": CANON_PROJ},
           what="切端返回后改选投影档")
    _, v_after_switch = cli.get("/对读脊")
    rec.require(bag, "切端后再读对读脊：关系仍跟选定真源（投影放/实测挡/打架）",
                v_after_switch["truth"]["truth_source"] == CANON_PROJ
                and v_after_switch["truth"]["projection_verdict"]["phrase"] == PROJ_ALLOW
                and v_after_switch["truth"]["measured_verdict"]["phrase"] == MEAS_BLOCK
                and v_after_switch["truth"]["conflict"] is True,
                json.dumps(v_after_switch["truth"], ensure_ascii=False)[:400])
    r_proj = api_ok(cli, rec, bag, "POST", "/入缓条",
                    {"device_id": 1, "payload": ROSTER_BACK_PROJ},
                    what="切端返回·甲·投影档笔（应放行 31→32）")
    assert_receipt_shape(rec, bag, r_proj, source=CANON_PROJ, ok=True, status="在缓",
                         pv_phrase=PROJ_ALLOW, mv_phrase=MEAS_BLOCK,
                         depth_before=31, depth_after=32, conflict=True)

    # —— 乙夹具终检 + 名册终检：切端往返没有改写乙。 ——
    _, rows_end = cli.get("/入缓条")
    yi_end = find_buffer_row(rows_end, payload=YI_FIXTURE_PAYLOAD, device_id=2)
    rec.require(bag, "切端往返后脊端乙夹具仍与快照逐字段一致",
                yi_end is not None and all(yi_end[k] == yi_sig[k] for k in yi_sig),
                f"before={yi_sig} after={ {k: yi_end.get(k) for k in yi_sig} if yi_end else None }")
    yi_count = sum(1 for r in rows_end if r.get("device_id") == 2)
    rec.require(bag, "乙端入缓行仍只有夹具一行", yi_count == 1, f"device2 rows={yi_count}")
    _, roster_end = cli.get("/端名册")
    rec.require(bag, "端名册两端仍在",
                {d.get("name") for d in roster_end} >= {"脊端甲", "脊端乙"},
                json.dumps([(d.get("id"), d.get("name")) for d in roster_end], ensure_ascii=False))
    _, final_v = cli.get("/对读脊")
    rec.check(bag, "末次对读脊原文标出此刻认投影且含最近切端回执",
              f"真源听法={CANON_PROJ}(投影)" in final_v["projection"]["projection"]
              and ROSTER_BACK_PROJ in (final_v.get("last_truth_verdict") or {}).get("payload", ""),
              final_v["projection"]["projection"][:320])


# ---------------------------------------------------------------------------
# 外部已运行栈的只读/轻量契约探测（--base-url）
# ---------------------------------------------------------------------------

def bag_live_probe(rec: Recorder, base_url: str) -> None:
    bag = "00-preflight"
    cli = Client(base_url)
    rec.add_client(bag, cli)
    _, health = cli.get("/健康")
    rec.require(bag, f"外部栈 {base_url} /健康", isinstance(health, dict) and health.get("ok"),
                str(health)[:200])
    _, v = cli.get("/对读脊")
    rec.require(bag, "外部栈对读脊有投影原文",
                bool((v.get("projection") or {}).get("projection")), str(v)[:200])
    _, w = cli.get("/水位读")
    rec.require(bag, "外部栈水位读有深度与真源档",
                isinstance(w.get("depth"), int) and w.get("truth_source") in (CANON_PROJ, CANON_MEAS),
                f"depth={w.get('depth')} source={w.get('truth_source')}")
    _, p = cli.get("/策略页")
    rec.require(bag, "外部栈策略页有 truth_source 切换值",
                p.get("truth_source") in (CANON_PROJ, CANON_MEAS), str(p.get("truth_source")))
    _, rc = cli.get("/入缓真源/回执")
    rec.check(bag, "外部栈回执台账接口可读（列表）", isinstance(rc, list), f"type={type(rc)}")


# ---------------------------------------------------------------------------
# 编排
# ---------------------------------------------------------------------------

def run_bag(rec: Recorder, key: str, fn, *args) -> None:
    rec.bags[key]["started_at"] = datetime.now().isoformat(timespec="seconds")
    t0 = time.time()
    try:
        fn(*args)
        rec.finish_bag(key)
    except BagFail as e:
        rec.finish_bag(key, error=str(e))
    except Exception as e:  # 袋内意外异常也要落记录，且不拖垮其它袋
        import traceback
        rec.finish_bag(key, error=f"{type(e).__name__}: {e}\n{traceback.format_exc()[-1600:]}")
    finally:
        rec.bags[key]["elapsed"] = round(time.time() - t0, 2)


def parse_args(argv=None):
    ap = argparse.ArgumentParser(description="遥测脊入缓真源听法 六袋对拍脚本（标准库）")
    ap.add_argument("--base-url", default=os.environ.get("DUIPAI_BASE_URL"),
                    help="对已运行的栈做契约探测（不 spawn、不写六袋场景）")
    ap.add_argument("--records-dir", default=str(RECORDS_DIR))
    ap.add_argument("--run-dir", default=None, help="实例 DB/日志目录（默认 /tmp/duipai-truth-runs/<ts>）")
    ap.add_argument("--server-python", default=None, help="启动 uvicorn 的 Python（默认自动发现含 fastapi 的解释器）")
    ap.add_argument("--keep-run-dir", action="store_true", help="结束后保留运行目录（默认保留，便于查 DB/日志）")
    return ap.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    records_dir = Path(args.records_dir)
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    run_dir = Path(args.run_dir) if args.run_dir else Path("/tmp/duipai-truth-runs") / ts
    run_dir.mkdir(parents=True, exist_ok=True)

    if args.base_url:
        rec = Recorder(records_dir, run_dir, mode=f"external:{args.base_url}", servers=[
            {"name": "external", "base": args.base_url, "db": "(external)", "python": sys.executable}])
        print(f"[duipai] 外部栈契约探测：{args.base_url}；记录目录 {records_dir}")
        run_bag(rec, "00-preflight", bag_live_probe, rec, args.base_url)
        # 其余袋标记为跳过（外部模式不构造场景）。
        for key, _, _ in BAG_META[1:]:
            rec.bags[key]["status"] = "SKIPPED"
        result_path = rec.write_reports(0.0)
        failed = rec.total_failed + rec.bag_errors
        print(f"[duipai] 报告：{result_path}；失败检查={rec.total_failed}")
        return 1 if failed else 0

    py = discover_python(args.server_python)
    port_a, port_b = free_port(), free_port()
    rig_a = Rig("实例A-主袋/半10/三帧/重开/切端", run_dir / "main.db", port_a, py,
                run_dir / "main-uvicorn.log")
    rig_b = Rig("实例B-齐读10甲独立袋", run_dir / "qidu.db", port_b, py,
                run_dir / "qidu-uvicorn.log")
    rec = Recorder(records_dir, run_dir, mode="self-spawn", servers=[
        {"name": rig_a.name, "base": rig_a.base, "db": str(rig_a.db_path),
         "python": py, "port": port_a},
        {"name": rig_b.name, "base": rig_b.base, "db": str(rig_b.db_path),
         "python": py, "port": port_b},
    ])
    print(f"[duipai] run_dir={run_dir}")
    print(f"[duipai] python={py}")
    print(f"[duipai] A={rig_a.base} DB={rig_a.db_path}")
    print(f"[duipai] B={rig_b.base} DB={rig_b.db_path}")

    t0 = time.time()

    def bag_client(key: str, rig: Rig) -> Client:
        # 每袋一个 Client：流量日志按袋归档，互不串报文。
        c = Client(rig.base)
        rec.add_client(key, c)
        return c

    try:
        rig_a.start()
        rig_b.start()
        run_bag(rec, "00-preflight", bag_preflight, rec, rig_a,
                bag_client("00-preflight", rig_a))
        run_bag(rec, "01-main-bag", bag_main, rec, rig_a,
                bag_client("01-main-bag", rig_a))
        run_bag(rec, "02-qidu-10jia", bag_qidu, rec, rig_b,
                bag_client("02-qidu-10jia", rig_b))
        run_bag(rec, "03-half-10", bag_half, rec, rig_a,
                bag_client("03-half-10", rig_a))
        run_bag(rec, "04-three-frames", bag_frames, rec, rig_a,
                bag_client("04-three-frames", rig_a))
        # 05 内部会 restart rig_a 并自建 cli2 注册到本袋；传入的袋级 cli 负责重开前报文。
        run_bag(rec, "05-reopen", bag_reopen, rec, rig_a,
                bag_client("05-reopen", rig_a))
        run_bag(rec, "06-switch-roster", bag_roster_switch, rec, rig_a,
                bag_client("06-switch-roster", rig_a))
    finally:
        rig_a.stop()
        rig_b.stop()

    elapsed = time.time() - t0
    result_path = rec.write_reports(elapsed)
    print("\n" + "=" * 72)
    for key, title, _ in BAG_META:
        b = rec.bags[key]
        p = sum(1 for c in b["checks"] if c["ok"])
        f = sum(1 for c in b["checks"] if not c["ok"])
        print(f"  {b.get('status','?'):7s} {key:22s} {p:3d} PASS / {f:3d} FAIL  {title[:40]}")
    print("=" * 72)
    print(f"[duipai] 报告目录：{records_dir}")
    print(f"[duipai] 机器证据：{result_path}")
    print(f"[duipai] 运行目录（DB+日志保留）：{run_dir}")
    bad = rec.total_failed + rec.bag_errors
    print(f"[duipai] 总计失败检查={rec.total_failed} 袋异常={rec.bag_errors} 耗时={elapsed:.1f}s")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

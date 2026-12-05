<template>
  <div>
    <div class="page-head">
      <div>
        <h1>入缓条</h1>
        <p>上行采样写入缓冲；下一笔成败只认策略页选定的入缓真源（策略投影 / 水位实测）。</p>
      </div>
      <button class="secondary" @click="load">刷新</button>
    </div>
    <div class="panel">
      <div class="row">
        <label
          >端编号
          <input v-model.number="deviceId" type="number" min="1" />
        </label>
        <label
          >载荷
          <input v-model="payload" placeholder="如 温22.1" />
        </label>
        <button @click="send">写入入缓（对读癸）</button>
      </div>
      <p class="msg" :class="{ err }">{{ msg }}</p>
    </div>

    <div class="panel" v-if="receipt">
      <p><strong>本笔对读癸回执</strong></p>
      <div class="receipt-card" :class="receipt.ok ? 'rc-ok' : 'rc-bad'" data-testid="ingest-receipt">
        <div class="receipt-head">
          <span class="tag" :class="receipt.ok ? 'ok' : 'bad'">{{ receipt.ok ? "入缓通过" : "入缓挡住" }}</span>
          <strong data-testid="receipt-status">{{ receipt.status }}</strong>
          <span class="msg">真源档：{{ receipt.truth_source }}（认{{ receipt.truth_source_short }}侧）</span>
          <span class="tag" :class="receipt.conflict ? 'bad' : 'ok'">{{ receipt.conflict ? "本场投影/深度打架" : "两侧一致" }}</span>
        </div>
        <p class="mono receipt-detail">
          序={{ receipt.seq }} · 深度 {{ receipt.depth_before }}→{{ receipt.depth_after }} ·
          投影结论={{ receipt.projection_verdict?.phrase }}（{{ receipt.projection_verdict?.basis }}） ·
          实测结论={{ receipt.measured_verdict?.phrase }}（{{ receipt.measured_verdict?.state }}）
        </p>
        <p class="msg">{{ receipt.reason }}</p>
      </div>
    </div>

    <div class="panel">
      <p><strong>对读裁决回执台账（最近 {{ receipts.length }} 笔）</strong></p>
      <table>
        <thead>
          <tr>
            <th>时间</th>
            <th>端</th>
            <th>序</th>
            <th>载荷</th>
            <th>真源档</th>
            <th>投影结论</th>
            <th>实测结论</th>
            <th>成败</th>
            <th>态</th>
            <th>深度</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="t in receipts" :key="t.id" :data-receipt-id="t.id">
            <td class="mono">{{ t.at }}</td>
            <td>{{ t.device_name }}</td>
            <td>{{ t.seq }}</td>
            <td>{{ t.payload }}</td>
            <td>{{ t.truth_source }}</td>
            <td><span class="tag" :class="t.proj_block ? 'bad' : 'ok'">{{ t.proj_conclusion }}</span></td>
            <td><span class="tag" :class="t.measured_block ? 'bad' : 'ok'">{{ t.measured_conclusion }}</span></td>
            <td><span class="tag" :class="t.ok ? 'ok' : 'bad'">{{ t.ok ? "通过" : "挡住" }}</span></td>
            <td><span class="tag">{{ t.status }}</span></td>
            <td class="mono">{{ t.depth_before }}→{{ t.depth_after }}</td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="panel">
      <table>
        <thead>
          <tr>
            <th>序</th>
            <th>端</th>
            <th>载荷</th>
            <th>态</th>
            <th>时间</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="r in rows" :key="r.id">
            <td>{{ r.seq }}</td>
            <td>{{ r.device_name }}</td>
            <td>{{ r.payload }}</td>
            <td><span class="tag">{{ r.status }}</span></td>
            <td class="mono">{{ r.at }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from "vue";
import { api } from "../api";

const rows = ref([]);
const receipts = ref([]);
const receipt = ref(null);
const deviceId = ref(1);
const payload = ref("温22.0");
const msg = ref("");
const err = ref(false);

async function load() {
  const [buf, rc] = await Promise.all([
    api.get("/入缓条"),
    api.get("/入缓真源/回执").catch(() => []),
  ]);
  rows.value = buf;
  receipts.value = rc;
}
async function send() {
  err.value = false;
  msg.value = "";
  try {
    const r = await api.post("/入缓条", { device_id: deviceId.value, payload: payload.value });
    receipt.value = r;
    msg.value = r.ok
      ? `已按「${r.truth_source}」入缓：${r.status}`
      : `本笔被「${r.truth_source}」裁决挡住：${r.status}`;
    await load();
  } catch (e) {
    err.value = true;
    msg.value = String(e.message || e);
  }
}
onMounted(load);
</script>

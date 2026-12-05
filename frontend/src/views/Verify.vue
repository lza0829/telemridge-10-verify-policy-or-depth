<template>
  <div>
    <div class="page-head">
      <div>
        <h1>对读脊</h1>
        <p>投影原文与水位读实测同屏对读；同一次刷新内看投影、深度、软硬水位与对读癸回执。</p>
      </div>
      <div class="row">
        <label class="poll-label">
          <input type="checkbox" v-model="polling" /> 三帧连看（3s 自动刷新）
        </label>
        <button class="secondary" @click="load">刷新</button>
      </div>
    </div>

    <div class="panel" v-if="data?.truth">
      <div
        class="source-banner"
        :class="data.truth.truth_source === '策略投影' ? 'src-proj' : 'src-meas'"
        data-testid="truth-source-marker"
      >
        <div class="source-banner-main">
          <span class="source-kicker">此刻入缓认的真源</span>
          <strong class="source-name">{{ data.truth.truth_source }}</strong>
          <span class="source-sub">
            {{ data.truth.truth_source === "策略投影"
              ? "入缓成败只跟对读脊投影结论，实测深度不得单独翻案"
              : "入缓成败只跟实测深度↔软硬水位关系，投影文案不得翻案" }}
          </span>
        </div>
        <span class="tag" :class="data.truth.conflict ? 'bad' : 'ok'" data-testid="conflict-flag">
          {{ data.truth.conflict ? "投影与深度打架" : "两侧一致" }}
        </span>
      </div>

      <div class="verdict-grid">
        <div class="verdict-card" :class="data.truth.projection_verdict.block ? 'v-block' : 'v-allow'">
          <p class="verdict-title">投影结论（对读脊原文口径）</p>
          <p class="verdict-phrase mono" data-testid="proj-verdict">{{ data.truth.projection_verdict.phrase }}</p>
          <p class="verdict-basis">{{ data.truth.projection_verdict.basis }}</p>
          <p class="verdict-raw mono">原文：{{ data.projection?.projection }}</p>
        </div>
        <div class="verdict-card" :class="data.truth.measured_verdict.block ? 'v-block' : 'v-allow'">
          <p class="verdict-title">实测结论（水位读深度↔软硬水位）</p>
          <p class="verdict-phrase mono" data-testid="meas-verdict">{{ data.truth.measured_verdict.phrase }}</p>
          <p class="verdict-basis">{{ data.truth.measured_verdict.state }}</p>
          <p class="verdict-raw mono">
            深度={{ data.truth.depth }} / 上限={{ data.truth.buffer_cap }} · 软={{
              data.truth.soft_water
            }}
            · 硬={{ data.truth.hard_water }}
          </p>
        </div>
      </div>

      <p v-if="data.truth.conflict" class="conflict-banner" data-testid="conflict-desc">
        ⚠ {{ data.truth.conflict_desc }}。同一场打架下，把策略页真源档拨到另一侧，下一笔对读癸的成败必须相反。
      </p>

      <div class="panel inner">
        <p><strong>打架夹具（页面上造投影结论，不改接口说明）</strong></p>
        <div class="row">
          <label>
            拨定投影结论
            <select v-model="projChoice" data-testid="proj-call-select">
              <option value="高压须挡">高压须挡</option>
              <option value="宽松可入">宽松可入</option>
              <option value="自动">恢复自动（随深度对硬水位）</option>
            </select>
          </label>
          <button @click="applyProjCall" :disabled="busy">拨定投影</button>
          <button class="secondary" @click="clearProjCall" :disabled="busy">投影恢复自动</button>
          <span class="msg" :class="{ err: callErr }">{{ callMsg }}</span>
        </div>
        <p class="msg">
          用法：先在水位读/入缓条把实测深度造到软下（或硬上），再在此把投影拨成相反结论，即得到可核的打架场；
          然后去策略页切换真源档，到入缓条写下一笔对读癸，回执成败必须只跟当前档。
        </p>
      </div>

      <p v-if="data.last_truth_verdict" class="receipt-line" data-testid="last-receipt">
        <strong>最近对读癸回执</strong>：
        <span
          class="tag"
          :class="data.last_truth_verdict.ok ? 'ok' : 'bad'"
        >
          {{ data.last_truth_verdict.ok ? "通过" : "挡住" }}
        </span>
        <span class="mono">
          第{{ data.last_truth_verdict.seq }}笔 · 载荷「{{ data.last_truth_verdict.payload }}」·
          真源={{ data.last_truth_verdict.truth_source }} ·
          投影={{ data.last_truth_verdict.proj_conclusion }} ·
          实测={{ data.last_truth_verdict.measured_conclusion }} ·
          态={{ data.last_truth_verdict.status }} ·
          深度 {{ data.last_truth_verdict.depth_before }}→{{ data.last_truth_verdict.depth_after }} ·
          {{ data.last_truth_verdict.at }}
        </span>
      </p>
    </div>
    <div class="panel" v-else><p class="msg">正在读取对读脊…</p></div>
  </div>
</template>

<script setup>
import { onMounted, onUnmounted, ref } from "vue";
import { api } from "../api";

const data = ref(null);
const polling = ref(true);
const projChoice = ref("高压须挡");
const busy = ref(false);
const callMsg = ref("");
const callErr = ref(false);
let timer = null;

async function load(syncChoice = false) {
  try {
    data.value = await api.get("/对读脊");
    // 仅在首载/拨定后让下拉跟随后端当前的手拨结论；轮询不重置用户待选。
    if (syncChoice) {
      const pv = data.value?.truth?.projection_verdict;
      projChoice.value = pv?.pinned ? pv.phrase : "自动";
    }
  } catch (e) {
    callErr.value = true;
    callMsg.value = String(e.message || e);
  }
}

async function applyProjCall() {
  busy.value = true;
  callErr.value = false;
  callMsg.value = "";
  try {
    const body = projChoice.value === "自动" ? { verdict: "自动" } : { verdict: projChoice.value };
    await api.post("/对读脊/投影裁决", body);
    callMsg.value = `投影已拨为「${projChoice.value}」，已计入同一次对读刷新`;
    await load(true);
  } catch (e) {
    callErr.value = true;
    callMsg.value = String(e.message || e);
  } finally {
    busy.value = false;
  }
}

async function clearProjCall() {
  projChoice.value = "自动";
  await applyProjCall();
}

onMounted(() => {
  load(true);
  timer = setInterval(() => {
    if (polling.value) load();
  }, 3000);
});
onUnmounted(() => {
  if (timer) clearInterval(timer);
});
</script>

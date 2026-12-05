<template>
  <div>
    <div class="page-head">
      <div>
        <h1>水位读</h1>
        <p>当前实测深度相对软硬水位；并标出此刻入缓真源档与两侧裁决站在哪一边。</p>
      </div>
      <button class="secondary" @click="load">刷新</button>
    </div>
    <div class="hero-strip" v-if="w">
      <div class="stat"><b>{{ w.depth }}</b><span>当前实测深度</span></div>
      <div class="stat"><b>{{ w.soft_water }}</b><span>软水位</span></div>
      <div class="stat"><b>{{ w.hard_water }}</b><span>硬水位</span></div>
      <div class="stat"><b>{{ w.buffer_cap }}</b><span>缓冲上限</span></div>
    </div>
    <div class="panel" v-if="w">
      <div class="source-banner" :class="w.truth_source === '策略投影' ? 'src-proj' : 'src-meas'">
        <div class="source-banner-main">
          <span class="source-kicker">此刻入缓真源听法</span>
          <strong class="source-name" data-testid="water-truth-source">{{ w.truth_source }}</strong>
          <span class="source-sub">
            {{ w.truth_source === "策略投影"
              ? "裁决站在对读脊投影一侧：本笔成败跟投影结论，不跟此处深度单独翻案"
              : "裁决站在水位实测一侧：本笔成败跟深度对软硬水位的可核关系，不跟投影文案" }}
          </span>
        </div>
        <span class="tag" :class="w.conflict ? 'bad' : 'ok'" data-testid="water-conflict-flag">
          {{ w.conflict ? "投影与深度打架" : "投影与深度一致" }}
        </span>
      </div>

      <p>
        软水位：
        <span class="tag" :class="w.over_soft ? 'warn' : 'ok'">{{ w.over_soft ? "已过" : "未过" }}</span>
        硬水位：
        <span class="tag" :class="w.over_hard ? 'bad' : 'ok'">{{ w.over_hard ? "已过" : "未过" }}</span>
      </p>

      <div class="verdict-grid">
        <div class="verdict-card" :class="w.measured_verdict.block ? 'v-block' : 'v-allow'" data-testid="water-meas-card">
          <p class="verdict-title">实测裁决（本页口径）</p>
          <p class="verdict-phrase mono" data-testid="water-meas-verdict">{{ w.measured_verdict.phrase }}</p>
          <p class="verdict-basis">{{ w.measured_verdict.reason }}</p>
        </div>
        <div class="verdict-card" :class="w.projection_verdict.block ? 'v-block' : 'v-allow'" data-testid="water-proj-card">
          <p class="verdict-title">对读脊投影结论（旁读）</p>
          <p class="verdict-phrase mono" data-testid="water-proj-verdict">{{ w.projection_verdict.phrase }}</p>
          <p class="verdict-basis">{{ w.projection_verdict.basis }}</p>
        </div>
      </div>

      <p v-if="w.conflict" class="conflict-banner">
        ⚠ 两侧结论相反：若策略页真源档为「{{ w.truth_source }}」，入缓条下一笔只按
        「{{ w.truth_source === '策略投影' ? w.projection_verdict.phrase : w.measured_verdict.phrase }}」裁决；
        拨到另一侧后同一打架场的成败必须相反。
      </p>
      <p class="msg">策略页的软水位、硬水位与本页同值（同一条 policy 行）。</p>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from "vue";
import { api } from "../api";
const w = ref(null);
async function load() {
  w.value = await api.get("/水位读");
}
onMounted(load);
</script>

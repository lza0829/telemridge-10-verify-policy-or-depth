<template>
  <div>
    <div class="page-head">
      <div>
        <h1>策略页</h1>
        <p>缓冲上限、软硬水位、补传窗秒、冻结总开关；新增「入缓真源听法」切换。</p>
      </div>
      <button class="secondary" @click="load">刷新</button>
    </div>
    <div class="panel" v-if="form">
      <div class="row">
        <label>缓冲上限<input v-model.number="form.buffer_cap" type="number" /></label>
        <label>软水位<input v-model.number="form.soft_water" type="number" /></label>
        <label>硬水位<input v-model.number="form.hard_water" type="number" /></label>
        <label>
          入缓真源听法
          <select v-model="form.truth_source" data-testid="truth-source-select">
            <option value="策略投影">策略投影（听对读脊投影）</option>
            <option value="水位实测">水位实测（听深度对软硬水位）</option>
          </select>
        </label>
        <label>补传窗秒<input v-model.number="form.replay_window_sec" type="number" /></label>
        <label
          >冻结
          <select v-model="form.frozen">
            <option>否</option>
            <option>是</option>
          </select>
        </label>
        <button @click="save">保存策略</button>
      </div>
      <div class="truth-explain" :class="form.truth_source === '策略投影' ? 'is-proj' : 'is-meas'">
        <p>
          <strong>当前真源档：{{ form.truth_source }}</strong>
          <span v-if="form.truth_source === '策略投影'">
            —— 对外入缓成败以对读脊投影结论为准：投影报「高压须挡」就挡、报「宽松可入」就放；
            水位读实测深度再低或再高，也不得单独把成败改成相反。
          </span>
          <span v-else>
            —— 对外入缓成败以水位实测深度相对软/硬水位的可核关系为准：
            深度已回软水位之下必须放行，深度已过硬水位必须挡；投影仍写高压也不得翻案。
          </span>
        </p>
        <p class="msg">
          策略页软/硬水位与水位读旁读同值；切换会持久化，重新打开对读脊、切端名册再返回都仍跟这一档。
        </p>
      </div>
      <p class="msg" :class="{ err }">{{ msg }}</p>
    </div>
  </div>
</template>

<script setup>
import { onMounted, reactive, ref } from "vue";
import { api } from "../api";
const form = reactive({});
const msg = ref("");
const err = ref(false);
async function load() {
  Object.assign(form, await api.get("/策略页"));
  // 后端可能返回归一前的别名；下拉只认两档规范值。
  if (form.truth_source !== "策略投影" && form.truth_source !== "水位实测") {
    form.truth_source = form.truth_source_short === "投影" ? "策略投影" : "水位实测";
  }
}
async function save() {
  err.value = false;
  try {
    const saved = await api.post("/策略页", {
      buffer_cap: form.buffer_cap,
      soft_water: form.soft_water,
      hard_water: form.hard_water,
      truth_source: form.truth_source,
      replay_window_sec: form.replay_window_sec,
      frozen: form.frozen,
    });
    Object.assign(form, saved);
    msg.value = `策略已保存：入缓真源听法 = ${saved.truth_source}`;
  } catch (e) {
    err.value = true;
    msg.value = String(e.message || e);
  }
}
onMounted(load);
</script>

<template>
  <div
    class="count-card"
  >
    <div>
      <h2>{{ countCardData.count }}</h2>
      <p>{{ countCardData.title }}</p>
    </div>

    <SparkLineChart
      :chartData="countCardData"
    />
  </div>
</template>

<script>
import SparkLineChart from "./SparkLineChart.vue";

export default {
  name: "CountCard",

  components: {
    SparkLineChart
  },

  props: {
    countCardData: {
      type: Object,
      required: true
    }
  }
};
</script>

<style scoped>
.count-card {
  width: 300px;
  height: 120px;

  display: flex;
  justify-content: space-between;
  align-items: center;

  padding: 20px;

  border-radius: 12px;

  background: #f5f8ff;

  border-left: 4px solid #fba800;

  box-shadow: 0 2px 8px rgba(0,0,0,.08);
}

.count-card h2 {
  font-size: 38px;
  margin: 0;
}

.count-card p {
  color: #666;
  margin-top: 5px;
}
</style>
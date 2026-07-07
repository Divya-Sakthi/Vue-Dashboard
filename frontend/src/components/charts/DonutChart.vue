<template>
  <div>
    <apexchart
      v-if="series.length"
      type="donut"
      width="500"
      :options="chartOptions"
      :series="series"
    />
  </div>
</template>

<script>
import { computed } from "vue"
import VueApexCharts from "vue3-apexcharts"

export default {
  name: "DonutChart",

  components: {
    apexchart: VueApexCharts
  },

  props: {
    chartData: {
      type: Array,
      default: () => []
    }
  },

  setup(props) {

    console.log("Donut Data:", props.chartData)

    const series = computed(() =>
      props.chartData.map(item => Number(item.count))
    )

    const chartOptions = computed(() => ({
      labels: props.chartData.map(item => item.meal),

      chart: {
        type: "donut"
      },

      legend: {
        position: "bottom"
      },

      dataLabels: {
        enabled: true
      },

      colors: [
        "#FF9800",
        "#4CAF50",
        "#03A9F4"
      ]
    }))

    return {
      series,
      chartOptions
    }
  }
}
</script>
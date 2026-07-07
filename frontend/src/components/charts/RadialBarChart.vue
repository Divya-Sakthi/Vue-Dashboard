<template>
  <apexchart
    type="radialBar"
    height="380"
    :options="chartOptions"
    :series="series"
  />
</template>

<script>
import { ref, watch } from "vue"
import VueApexCharts from "vue3-apexcharts"
export default {
  name: "RadialBarChart",
   components: {
    apexchart: VueApexCharts
  },
  props: {
    chartData: {
      type: Array,
      required: true
    }
  },

 setup(props) {
  const series = ref([])
  const chartOptions = ref({})

  const buildChart = () => {
    const data = props.chartData || []

    series.value = data.map(i => Number(i.value || 0))

    const total = series.value.reduce((a, b) => a + b, 0)

    chartOptions.value = {
      chart: { type: "radialBar", height: 380 },
      labels: data.map(i => i.label),

      plotOptions: {
        radialBar: {
          hollow: { size: "35%" },
          dataLabels: {
            total: {
              show: true,
              label: "TOTAL",
              formatter: () => total
            }
          }
        }
      }
    }
  }

  watch(() => props.chartData, buildChart, {
    immediate: true,
    deep: true
  })

  return { series, chartOptions }
}
}
</script>
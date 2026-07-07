<template>
  <apexchart
    type="radar"
    height="500"
    :options="chartOptions"
    :series="series"
  />
</template>

<script>
import { ref, watch } from "vue"
import VueApexCharts from "vue3-apexcharts"

export default {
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

    const buildChart = (data) => {
      if (!data || !data.length) return

      series.value = [
        {
          name: "Performance Measure",
          data: data.map(i => Number(i.performance_measure || 0))
        },
        {
          name: "Achieved",
          data: data.map(i => Number(i.achieved || 0))
        }
      ]

      chartOptions.value = {
        chart: {
          type: "radar",
          toolbar: { show: true }
        },

        xaxis: {
          categories: data.map(item => item.kpi_title || ""),
          labels: {
            show: true,
            rotate: 0,
            style: {
              fontSize: "12px",
              fontWeight: 600,
              colors: "#333"
            }
          }
        },

        dataLabels: {
          enabled: true
        },

        plotOptions: {
          radar: {
            size: 140,
            polygons: {
              strokeColors: "#e9e9e9",
              fill: {
                colors: ["#f8f8f8", "#fff"]
              }
            }
          }
        },

        markers: {
          size: 4,
          colors: ["#fff"],
          strokeWidth: 2
        },

        colors: ["#008FFB", "#00E396"],

        yaxis: {
          min: 95,
          max: 101,
          tickAmount: 6,
          labels: {
            formatter: (val, idx) =>
              idx % 2 === 0 ? val.toFixed(1) : ""
          }
        },

        tooltip: {
          y: {
            formatter: val => Number(val).toFixed(2)
          }
        }
      }
    }

    watch(
      () => props.chartData,
      (val) => buildChart(val),
      { immediate: true, deep: true }
    )

    return {
      series,
      chartOptions
    }
  }
}
</script>
<template>
  <div>
    <apexchart
      v-if="series.length"
      type="line"
      height="450"
      :options="chartOptions"
      :series="series"
    />

    <div
      v-else
      class="text-center mt-5 text-gray-500"
    >
      No data available for selected filters.
    </div>
  </div>
</template>

<script>
import { computed } from "vue"
import VueApexCharts from "vue3-apexcharts"

export default {
  name: "SlopeChart",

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

    const series = computed(() => {
      return props.chartData || []
    })

    const chartOptions = computed(() => ({
      chart: {
        type: "line",
        height: 450,
        toolbar: {
          show: true
        },
        zoom: {
          enabled: false
        }
      },

      xaxis: {
        categories: [
          "Week 1",
          "Week 2",
          "Week 3",
          "Week 4"
        ],
        title: {
          text: "Weeks"
        }
      },

      yaxis: {
        title: {
          text: "Rating"
        },
        min: 0,
        max: 5,
        tickAmount: 5
      },

      stroke: {
        curve: "smooth",
        width: 3
      },

      markers: {
        size: 5
      },

      dataLabels: {
        enabled: true
      },

      tooltip: {
        shared: true,
        intersect: false,
        y: {
          formatter: (val) => Number(val).toFixed(2)
        }
      },

      legend: {
        position: "bottom",
        horizontalAlign: "center"
      },

      colors: [
        "#008FFB",
        "#00E396",
        "#FEB019",
        "#FF4560",
        "#775DD0",
        "#546E7A",
        "#26A69A",
        "#D10CE8"
      ]
    }))

    return {
      series,
      chartOptions
    }
  }
}
</script>

<style scoped>
.text-center {
  text-align: center;
}
</style>
<template>
  <div>
    <apexchart
      type="bar"
      height="600"
      :options="chartOptions"
      :series="chartData"
    />
  </div>
</template>

<script>
import VueApexCharts from "vue3-apexcharts"

export default {
  name: "BarChart",

  components: {
    apexchart: VueApexCharts
  },

  props: {
    chartData: {
      type: Array,
      default: () => []
    }
  },

  data() {
    return {
      chartOptions: {
        chart: {
          type: "bar",
          height: 600,
          toolbar: {
            show: true
          }
        },

        plotOptions: {
          bar: {
            horizontal: false,
            columnWidth: "60%"
          }
        },

        xaxis: {
          categories: [
            "Week 1",
            "Week 2",
            "Week 3",
            "Week 4"
          ]
        },

        yaxis: {
          min: 0,
          max: 5
        },

        dataLabels: {
          enabled: false
        },

        legend: {
          position: "bottom"
        }
      }
    }
  },

  mounted() {
    
  }
}
</script>
<template>
  <apexchart
    type="line"
    height="70"
    width="120"
    :options="chartOptions"
    :series="series"
  />
</template>

<script>
import { ref } from "vue";
import VueApexCharts from "vue3-apexcharts";

export default {
  name: "SparkLineChart",

  components: {
    apexchart: VueApexCharts
  },

  props: {
    chartData: {
      type: Object,
      required: true
    }
  },

  setup(props) {
    const series = ref([
      {
        name: props.chartData.title,
        data: props.chartData.data || []
      }
    ]);

    const chartOptions = ref({
      chart: {
        type: "line",
        sparkline: {
          enabled: true
        },
        toolbar: {
          show: false
        }
      },

      stroke: {
        curve: "smooth",
        width: 3
      },

      colors: ["#fba800"],

      tooltip: {
        enabled: true
      },

      markers: {
        size: 0
      }
    });

    return {
      series,
      chartOptions
    };
  }
};
</script>
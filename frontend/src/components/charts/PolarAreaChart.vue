<template>
  <apexchart
    class="bg-white"
    type="polarArea"
    height="350"
    :options="chartOptions"
    :series="series"
  />
</template>

<script>
import { computed } from "vue";
import VueApexCharts from "vue3-apexcharts";

export default {
  name: "PolarAreaChart",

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
      if (!props.chartData?.length) return [];

      return props.chartData[0].counts || [];
    });

    const chartOptions = computed(() => ({
      chart: {
        type: "polarArea",
        toolbar: {
          show: true
        }
      },

      labels: props.chartData?.length
        ? props.chartData[0].categories
        : [],

      stroke: {
        colors: ["#fff"]
      },

      fill: {
        opacity: 0.8
      },

      legend: {
        position: "bottom"
      },

      colors: [
        "#fd2b94",
        "#fba800",
        "#6366f1",
        "#06b6d4",
        "#10b981",
        "#ef4444",
        "#8b5cf6",
        "#f97316"
      ],

      responsive: [
        {
          breakpoint: 480,
          options: {
            chart: {
              width: 200
            },
            legend: {
              position: "bottom"
            }
          }
        }
      ]
    }));

    return {
      series,
      chartOptions
    };
  }
};
</script>
<template>
  <apexchart
    type="line"
    height="500"
    :options="chartOptions"
    :series="series"
  />
</template>

<script>
import { computed } from "vue";
import VueApexCharts from "vue3-apexcharts";

export default {
  name: "StepLineChart",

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
    const series = computed(() => [
      {
        name: "Sewage Water Consumption (Litres)",
        data: props.chartData?.[0]?.capacities || []
      }
    ]);

    const chartOptions = computed(() => ({
      chart: {
        toolbar: {
          show: true
        },
        zoom: {
          enabled: false
        }
      },

      colors: ["#DC2626"],

      stroke: {
        curve: "stepline",
        width: 3,
        colors: ["#DC2626"]
      },

      markers: {
        size: 5,
        colors: ["#DC2626"],
        strokeColors: "#fff",
        strokeWidth: 2
      },

      xaxis: {
        categories: props.chartData?.[0]?.dates || [],
        title: {
          text: "Day"
        }
      },

      yaxis: {
        title: {
          text: "Sewage Water (Ltrs)"
        }
      },

      grid: {
        borderColor: "#e5e7eb",
        strokeDashArray: 4
      },

      tooltip: {
        y: {
          formatter: (val) => `${val} Ltrs`
        }
      },

      legend: {
        position: "top"
      }
    }));

    return {
      series,
      chartOptions
    };
  }
};
</script>
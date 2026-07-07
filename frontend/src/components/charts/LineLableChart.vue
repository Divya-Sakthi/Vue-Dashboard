<template>
  <apexchart
    type="line"
    height="500"
    :options="chartOptions"
    :series="series"
  />
</template>

<script>
import { ref } from "vue";
import VueApexCharts from "vue3-apexcharts";

export default {
  name: "LineLableChart",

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
    const series = ref(
      props.chartData[0].series
    );

    const chartOptions = ref({
      chart: {
        type: "line",
        height: 500,
        toolbar: {
          show: true
        }
      },

      colors: ["#008FFB", "#00E396"],

      stroke: {
        curve: "smooth",
        width: 3
      },

      dataLabels: {
        enabled: true
      },

      markers: {
        size: 5
      },

      xaxis: {
        categories:
          props.chartData[0].categories,

        labels: {
          rotate: -45
        },

        title: {
          text: "Function"
        }
      },

      yaxis: {
        title: {
          text: "Headcount"
        }
      },

      legend: {
        position: "bottom"
      }
    });

    return {
      series,
      chartOptions
    };
  }
};
</script>
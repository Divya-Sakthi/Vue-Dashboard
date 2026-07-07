<template>
  <apexchart
    type="scatter"
    height="400"
    :options="chartOptions"
    :series="series"
  />
</template>

<script>
import { ref } from "vue";
import VueApexCharts from "vue3-apexcharts";

export default {
  name: "BulletChart",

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
    const series = ref([
      {
        name: "Indicative",
        data: props.chartData[0].indicative.map((val, i) => [val, i])
      },
      {
        name: "Actual",
        data: props.chartData[0].actual.map((val, i) => [val, i])
      }
    ]);

    const chartOptions = ref({
      chart: {
        type: "scatter",
        toolbar: { show: true }
      },

      colors: ["#008FFB", "#00E396"],

      markers: {
        size: 16
      },

      xaxis: {
        title: {
          text: "Staff Count"
        },
        min: 0,
        max:
          Math.max(
            ...props.chartData[0].indicative,
            ...props.chartData[0].actual
          ) * 1.2
      },

      yaxis: {
        min: -0.5,
        max: props.chartData[0].functions.length - 0.5,

        labels: {
          formatter(val) {
            return props.chartData[0].functions[val];
          }
        }
      },

      tooltip: {
        custom({ seriesIndex, dataPointIndex, w }) {
          const funcName =
            props.chartData[0].functions[dataPointIndex];

          const value =
            w.config.series[seriesIndex].data[dataPointIndex][0];

          const seriesName =
            w.config.series[seriesIndex].name;

          return `
            <div style="padding:8px">
              <strong>${seriesName}</strong>: ${value}<br/>
              Function: ${funcName}
            </div>
          `;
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
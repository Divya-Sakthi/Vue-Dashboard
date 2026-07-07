<template>
  <apexchart
    type="heatmap"
    height="700"
    width="900"
    :options="chartOptions"
    :series="series"
  />
</template>

<script>
import { ref } from "vue";
import VueApexCharts from "vue3-apexcharts";

export default {
  name: "SafetyHeatMap",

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
      props.chartData[0].categories.map((cat, i) => ({
        name: cat,
        data: [
          {
            x: "Applicable",
            y: props.chartData[0].applicable[i] || 0
          },
          {
            x: "Actual",
            y: props.chartData[0].actual[i] || 0
          },
          {
            x: "Rating %",
            y: props.chartData[0].percentage[i] || 0
          }
        ]
      })).reverse()
    );

    const chartOptions = ref({
      chart: {
        toolbar: {
          show: true
        }
      },

      dataLabels: {
        enabled: true,
        style: {
          fontSize: "10px"
        }
      },

      plotOptions: {
        heatmap: {
          shadeIntensity: 0.5,
          colorScale: {
            ranges: [
              {
                from: 0,
                to: 25,
                color: "#FF4560",
                name: "Low"
              },
              {
                from: 26,
                to: 50,
                color: "#FEB019",
                name: "Medium"
              },
              {
                from: 51,
                to: 75,
                color: "#008FFB",
                name: "Good"
              },
              {
                from: 76,
                to: 100,
                color: "#00E396",
                name: "Excellent"
              }
            ]
          }
        }
      },

      xaxis: {
        type: "category"
      },

      legend: {
        show: true,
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
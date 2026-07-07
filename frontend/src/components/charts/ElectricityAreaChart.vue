<template>
  <apexchart
    type="area"
    height="400"
    :options="chartOptions"
    :series="series"
  />
</template>

<script>
import { ref, watch } from "vue";
import VueApexCharts from "vue3-apexcharts";

export default {
  name: "ElectricityAreaChart",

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
    const series = ref([]);
    const chartOptions = ref({});

    const updateChart = () => {
      if (!props.chartData?.length) {
        series.value = [];
        return;
      }

      const record = props.chartData[0];

      series.value = record.series || [];

      chartOptions.value = {
        chart: {
          type: "area",
          height: 400,
          toolbar: {
            show: true
          },
          zoom: {
            enabled: false
          }
        },

        colors: ["#8B5CF6"],

        dataLabels: {
          enabled: false
        },

        stroke: {
          curve: "smooth",
          width: 3
        },

        fill: {
          type: "gradient",
          gradient: {
            shadeIntensity: 1,
            opacityFrom: 0.45,
            gradientToColors: ["#C4B5FD"],
            opacityTo: 0.05,
            stops: [0, 90, 100]
          }
        },

        markers: {
          size: 5
        },

        grid: {
          borderColor: "#e5e7eb",
          strokeDashArray: 4
        },

        xaxis: {
          categories: record.categories || [],
          title: {
            text: "Date"
          }
        },

        yaxis: {
          title: {
            text: "Units Consumed"
          },
          labels: {
            formatter: function (val) {
              return Number(val).toLocaleString();
            }
          }
        },

        tooltip: {
          y: {
            formatter: function (val) {
              return `${Number(val).toLocaleString()} Units`;
            }
          }
        },

        legend: {
          show: true,
          position: "top"
        }
      };
    };

    watch(
      () => props.chartData,
      () => {
        updateChart();
      },
      { immediate: true, deep: true }
    );

    return {
      series,
      chartOptions
    };
  }
};
</script>

<style scoped>
</style>
<template>
  <apexchart
    class="bg-white"
    type="area"
    height="350"
    :options="chartOptions"
    :series="series"
  />
</template>

<script>
import { ref, watch } from "vue";
import VueApexCharts from "vue3-apexcharts";

export default {
  name: "StackedAreaChart",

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
          stacked: true,
          background: "transparent",
          height: 350,
          toolbar: {
            show: true
          },
          zoom: {
            enabled: false
          }
        },

        colors: ["#FFC300", "#2ECC71"],

        dataLabels: {
          enabled: false
        },

        stroke: {
          curve: "monotoneCubic",
          width: 3
        },

        fill: {
          type: "gradient",
          gradient: {
            opacityFrom: 0.6,
            opacityTo: 0.8
          }
        },

        legend: {
          position: "bottom",
          horizontalAlign: "center"
        },

        xaxis: {
          categories: record.categories || [],
          title: {
            text: "Day of Month"
          }
        },

        yaxis: {
          title: {
            text: "Liters"
          }
        },

        tooltip: {
          shared: true
        }
      };
    };

    watch(
      () => props.chartData,
      updateChart,
      { immediate: true, deep: true }
    );

    return {
      series,
      chartOptions
    };
  }
};
</script>
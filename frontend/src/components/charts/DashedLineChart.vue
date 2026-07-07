<template>
  <apexchart
    type="line"
    height="400"
    :options="chartOptions"
    :series="series"
  />
</template>

<script>
import { ref, watch } from "vue";
import VueApexCharts from "vue3-apexcharts";

export default {
  name: "DashedLineChart",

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
      if (!props.chartData?.length) return;

      const record = props.chartData[0];

      series.value = record.series;

      chartOptions.value = {
        chart: {
          type: "line",
          height: 400,
          toolbar: {
            show: true
          },
          zoom: {
            enabled: false
          }
        },

        colors: [
          "#008FFB",
          "#00E396"
        ],

        stroke: {
          width: [4, 4],
          curve: "straight",
          dashArray: [0, 8]
        },

        dataLabels: {
          enabled: false
        },

        markers: {
          size: 5,
          hover: {
            sizeOffset: 4
          }
        },

        xaxis: {
          categories: record.categories,
          title: {
            text: "Day"
          }
        },

        yaxis: {
          title: {
            text: "Water Consumption"
          }
        },

        tooltip: {
          shared: true,
          intersect: false
        },

        legend: {
          position: "top"
        },

        grid: {
          borderColor: "#f1f1f1"
        }
      };
    };

    watch(
      () => props.chartData,
      updateChart,
      {
        immediate: true,
        deep: true
      }
    );

    return {
      series,
      chartOptions
    };
  }
};
</script>
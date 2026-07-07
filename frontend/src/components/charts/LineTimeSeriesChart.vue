<template>
  <div class="chart-card">
    <apexchart
      type="area"
      height="350"
      :series="series"
      :options="chartOptions"
    />
  </div>
</template>

<script>
import { computed, ref } from "vue";
import VueApexCharts from "vue3-apexcharts";

export default {
  name: "LineTimeSeriesChart",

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
        name: "Garbage Collection",
        data: props.chartData?.[0]?.capacities || []
      }
    ]);

    const chartOptions = computed(() => ({
      chart: {
        type: "area",
        stacked: false,
        height: 350,
        zoom: { enabled: false },
        toolbar: { show: true }
      },

      colors: ["#1E88E5"],

      dataLabels: {
        enabled: false
      },

      stroke: {
        curve: "smooth",
        width: 4,
        colors: ["#1E88E5"]
      },

      markers: {
        size: 5,
        colors: ["#1E88E5"],
        strokeColors: "#fff",
        strokeWidth: 2,
        hover: {
          size: 7
        }
      },

      title: {
        text: "Daily Garbage Collection Capacity",
        align: "left",
        style: {
          fontSize: "16px",
          fontWeight: 600,
          color: "#111827"
        }
      },

      fill: {
        type: "gradient",
        gradient: {
          shade: "light",
          type: "vertical",
          shadeIntensity: 0.5,
          gradientToColors: ["#90CAF9"],
          inverseColors: false,
          opacityFrom: 0.8,
          opacityTo: 0.1,
          stops: [0, 100]
        }
      },

      grid: {
        borderColor: "#e5e7eb",
        strokeDashArray: 4
      },

      yaxis: {
        title: {
          text: "Capacity"
        }
      },

      xaxis: {
        categories: props.chartData?.[0]?.dates || [],
        title: {
          text: "Day"
        }
      },

      tooltip: {
        theme: "light",
        y: {
          formatter: (val) => `${val} units`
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

<style scoped>
.chart-card {
  background: #f5f8ff;
  border-radius: 16px;
  padding: 20px;
  border: 1px solid #dbeafe;
}
</style>
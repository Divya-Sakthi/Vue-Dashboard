<template>
  <div>
    <apexchart
      type="radialBar"
      height="300"
      :options="chartOptions"
      :series="series"
    />

    <div class="text-center mt-2 text-gray-700 font-semibold">
      Saudi National / Total :
      {{ saudi }} / {{ total }}
    </div>
  </div>
</template>

<script>
import { ref } from "vue";
import VueApexCharts from "vue3-apexcharts";

export default {
  name: "ManpowerRadial",

  components: {
    apexchart: VueApexCharts
  },

  props: {
    total: {
      type: Number,
      required: true
    },

    saudi: {
      type: Number,
      required: true
    }
  },

  setup(props) {
    const percentage =
      props.total > 0
        ? ((props.saudi / props.total) * 100).toFixed(2)
        : 0;

    const series = ref([
      Number(percentage)
    ]);

    const chartOptions = ref({
      chart: {
        type: "radialBar",
        offsetY: -20
      },

      plotOptions: {
        radialBar: {
          startAngle: -90,
          endAngle: 90,

          track: {
            background: "#e7e7e7"
          },

          dataLabels: {
            name: {
              show: false
            },

            value: {
              offsetY: -2,
              fontSize: "22px",
              formatter: () =>
                percentage + "%"
            }
          }
        }
      },

      labels: [
        "Saudization %"
      ]
    });

    return {
      series,
      chartOptions
    };
  }
};
</script>
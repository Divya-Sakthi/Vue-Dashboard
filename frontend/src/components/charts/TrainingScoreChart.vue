<template>
  <div>
    <apexchart
      type="bar"
      height="700"
      :options="chartOptions"
      :series="series"
    />
  </div>
</template>

<script>
import { computed } from "vue"
import VueApexCharts from "vue3-apexcharts"

export default {
  name: "TrainingScoreChart",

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
        name: "Planned",
        data: props.chartData.map(row =>
          Number(row.planned || 0)
        )
      },
      {
        name: "Conducted",
        data: props.chartData.map(row =>
          Number(row.conducted || 0)
        )
      }
    ])

    const chartOptions = computed(() => ({
      chart: {
        type: "bar",
        toolbar: {
          show: true
        }
      },

      plotOptions: {
        bar: {
          horizontal: true,
          borderRadius: 5,
          barHeight: "70%"
        }
      },

      colors: [
        "#008FFB",
        "#00E396"
      ],

      xaxis: {
        categories: props.chartData.map(
          row => row.topic
        ),
        title: {
          text: "Count"
        }
      },

      yaxis: {
        labels: {
          style: {
            fontSize: "13px"
          }
        }
      },

      legend: {
        position: "bottom",
        horizontalAlign: "center"
      },

      dataLabels: {
        enabled: true,

        formatter: function (val, opts) {

          if (opts.seriesIndex === 1) {

            const pct =
              props.chartData[
                opts.dataPointIndex
              ]?.achieved

            return pct
              ? `${val} (${pct}%)`
              : val
          }

          return val
        },

        offsetX: 15,

        style: {
          fontSize: "12px",
          colors: ["#000"]
        }
      },

      tooltip: {
        shared: true,
        intersect: false,

        y: {
          formatter: function (val, opts) {

            if (opts.seriesIndex === 1) {

              const pct =
                props.chartData[
                  opts.dataPointIndex
                ]?.achieved

              return pct
                ? `${val} (${pct}%)`
                : val
            }

            return val
          }
        }
      },

      grid: {
        borderColor: "#e7e7e7",
        row: {
          colors: ["#f3f3f3", "transparent"],
          opacity: 0.5
        }
      },

      noData: {
        text: "No Data Available"
      }
    }))

    return {
      series,
      chartOptions
    }
  }
}
</script>
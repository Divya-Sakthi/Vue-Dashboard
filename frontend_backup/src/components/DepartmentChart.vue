<template>
  <Bar
    :data="chartData"
    :options="chartOptions"
  />
</template>

<script setup>
import {
  Chart as ChartJS,
  Title,
  Tooltip,
  Legend,
  BarElement,
  CategoryScale,
  LinearScale
} from 'chart.js'

import { Bar } from 'vue-chartjs'

ChartJS.register(
  Title,
  Tooltip,
  Legend,
  BarElement,
  CategoryScale,
  LinearScale
)

const chartData = {
  labels: [
    'Management',
    'Maintenance',
    'HR',
    'SHE',
    'Operations'
  ],
  datasets: [
    {
      label: 'Activities',
      data: [35, 82, 24, 41, 95]
    }
  ]
}

const chartOptions = {
  responsive: true,
  maintainAspectRatio: false
}
</script>
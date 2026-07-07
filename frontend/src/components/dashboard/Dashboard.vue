

<template>
  <div style="padding:20px; background:white;">
    <div class="dashboard-header">

  <div class="header-logo">
    <img
      :src="companyLogo"
      alt="Company Logo"
    />
  </div>

  <div class="header-title">
    <h1>
      Monthly Progress Observation and Analysis -
      {{ selectedMonthLabel }} {{ filters.year }}
    </h1>

    <h2>
      7006 - East West Residential Compound for
      {{ filters.site }}
    </h2>
  </div>

  <div class="header-filters">

    <select v-model="filters.month">
      <option
        v-for="m in months"
        :key="m.value"
        :value="m.value"
      >
        {{ m.label }}
      </option>
    </select>

    <select v-model="filters.year">
      <option
        v-for="y in years"
        :key="y"
        :value="y"
      >
        {{ y }}
      </option>
    </select>

    <select v-model="filters.site">
      <option
        v-for="s in sites"
        :key="s"
        :value="s"
      >
        {{ s }}
      </option>
    </select>

    <button @click="applyFilters">
      Filter
    </button>

  </div>

</div>


    <div
      v-if="loading"
      class="spinner-wrapper"
    >
      <div class="spinner"></div>
      <p>Loading Data...</p>
    </div>

    <template v-else>


      <div class="chart-section">

        <h2 class="chart-title">
          KPI Performance Measure
        </h2>

        <RadarChart
          v-if="kpiData.length"
          :chartData="kpiData"
        />

        <div
          v-else
          class="empty"
        >
          No KPI Data Found
        </div>

      </div>


      <div class="chart-section">

        <h2 class="chart-title">
          Resident Satisfaction Survey
        </h2>

        <BarChart
          v-if="residentData.length"
          :chartData="residentData"
        />

        <div
          v-else
          class="empty"
        >
          No Resident Satisfaction Data Found
        </div>

      </div>
     
<div>

<div class="testimonial-header">

  <img
    :src="awardLeft"
    class="award-img"
    alt="Left Award"
  />

  <div class="header-content">
    <h1 class="resident-title">
      Our Happy
      <span class="resident-highlight">
        Residents
      </span>
    </h1>

    <p class="resident-subtitle">
      See how our residents rated us
    </p>
  </div>

  <img
    :src="awardRight"
    class="award-img"
    alt="Right Award"
  />

</div>

   <div
    v-if="customerSatisfaction.length"
    class="masonry ml-14 mt-8"
  >
    <TestiMonialsCard
      v-for="(data, index) in customerSatisfaction"
      :key="index"
      :testimonialsCardData="data"
    />
  </div>

  <div
    v-else
    class="text-center mt-5 text-gray-500"
  >
    No data available for selected filters.
  </div>

</div>

<div class="meals-laundry-section">
  <div class="col-span-6">

    <h1 class="text-3xl font-semibold text-center mt-10">
      Meals
      <span
        class="bg-gradient-to-t
        from-[#fd2b94]
        via-[#fba800]
        to-[#fd2b94]
        bg-clip-text
        text-transparent"
      >
        Summary
      </span>
    </h1>

    <div class="flex justify-center mt-5">
    
      <DonutChart
        v-if="mealsData.length"
        :chartData="mealsData"
      />

      <div
        v-else
        class="text-center text-gray-500 mt-10"
      >
        No Meals Data Found
      </div>

    </div>

  </div>

   
  <div class="laundry-card">
   
  <div class="laundry-left">

    <div class="laundry-count-row">
      <h2 class="count-number">
        {{ laundryData.length ? laundryData[0].data : 0 }}
      </h2>

      <span class="trip-label">
        Trips
      </span>
    </div>

    <p class="laundry-text">
      Laundry
    </p>

  </div>

  <img
    :src="laundry"
    alt="Laundry"
    class="laundry-icon"
  />
</div>
</div>
<div class="chart-section">

  <h1 class="catering-title">
  Catering and Laundry Services -
  <span class="gradient-text">
    Weekwise
  </span>
</h1>

  <SlopeChart
    v-if="cateringLaundryData.length"
    :chartData="cateringLaundryData"
  />

  <div
    v-else
    class="text-center mt-5 text-gray-500"
  >
    No data available
  </div>

</div>
<div class="chart-section">

  <h1 class="text-3xl font-semibold text-center mb-5 mt-5">
    Safety Training On
  </h1>

  <TrainingScoreChart
    v-if="trainingOnData.length"
    :chartData="trainingOnData"
  />

  <div
    v-else
    class="text-center mt-5 text-gray-500"
  >
    No data available for selected filters.
  </div>

</div>
<div class="chart-section">

  <h2 class="chart-title">
    Total Activities Done
  </h2>

  <RadialBarChart
    v-if="totalActivitiesData.length"
    :chartData="totalActivitiesData"
  />

  <div v-else class="empty">
    No Total Activities Data Found
  </div>

</div>
<!-- Manpower Summary -->

<div class="chart-section">

  <h1 class="text-3xl font-semibold text-center mb-5 mt-5">
    Manpower Summary
  </h1>

  <div
    v-if="manpowerSummaryData.length"
    class="flex gap-5 justify-center"
  >
    <div class="flex flex-col gap-4 w-full">
      <BulletChart
        :chartData="manpowerSummaryData"
      />
    </div>
  </div>

  <div
    v-else
    class="text-center mt-5 text-gray-500"
  >
    No data available for selected filters.
  </div>

</div>

<!-- Manpower Detail -->

<div class="chart-section">

  <h1 class="text-3xl font-semibold text-center mb-5 mt-5">
    Manpower Detail
  </h1>

  <div
    v-if="manpowerDetailsData.length"  
    style="
      display:flex;
      justify-content:center;
      gap:24px;
      margin:20px 0;
    "
    class="ml-[10px] my-[20px] w-full h-[100px] flex gap-10" 
  >
    <CountCard
      :countCardData="{
        count: manpowerDetailsData[0].totals.indicative,
        title: 'Indicative Total',
        data: manpowerDetailsData[0].series[0].data
      }"
    />

    <CountCard
      :countCardData="{
        count: manpowerDetailsData[0].totals.actual,
        title: 'Actual Total',
        data: manpowerDetailsData[0].series[1].data
      }"
    />
  </div>

  <div
    v-if="manpowerDetailsData.length"
    class="flex gap-5 justify-center"
  >
    <div class="flex flex-col gap-4 w-full">
      <LineLableChart
        :chartData="manpowerDetailsData"
      />
    </div>
  </div>

  <div
    v-else
    class="text-center mt-5 text-gray-500"
  >
    No data available for selected filters.
  </div>

</div>
<div class="chart-section">

  <h1 class="text-3xl font-semibold text-center mb-5 mt-5">
    Total Manpower vs Saudi National
  </h1>

  <div
    v-if="manpowerSaudiNationalData.length"
    class="flex justify-center"
  >
    <ManpowerRadial
      :total="manpowerSaudiNationalData[0].total_sum"
      :saudi="manpowerSaudiNationalData[0].nationals_sum"
    />
  </div>

  <div
    v-if="manpowerSaudiNationalData.length"
    class="mt-6"
  >
    <SaudiNationalizationChart
      :chartData="manpowerSaudiNationalData"
    />
  </div>

  <div
    v-else
    class="text-center mt-5 text-gray-500"
  >
    No data available for selected filters.
  </div>

</div>
<div>
  <div>
    <h1 class="text-3xl font-semibold text-center mb-3 mt-5 pt-5">
      Safety and Environment -
      <span
        class="bg-gradient-to-t from-[#fd2b94] via-[#fba800] to-[#fd2b94] bg-clip-text text-transparent"
      >
        Casewise
      </span>
    </h1>
  </div>

  <div class="flex gap-5 justify-center">
    <div
      v-if="safetyEnvironmentData.length"
      class="flex flex-col gap-4 w-full"
    >
      <PolarAreaChart
        :chartData="safetyEnvironmentData"
      />
    </div>

    <div
      v-else
      class="text-center mt-5 text-gray-500"
    >
      No data available for selected filters.
    </div>
  </div>
</div>
<div class="chart-section">

  <h1 class="text-3xl font-semibold text-center mb-3 mt-5 pt-5">
    Electricity Consumption -
    <span
      class="bg-gradient-to-t
      from-[#fd2b94]
      via-[#fba800]
      to-[#fd2b94]
      bg-clip-text
      text-transparent"
    >
      Daywise
    </span>
  </h1>

  <div
    v-if="electricityData.length"
    class="ml-[10px] my-[20px] w-full h-[100px] flex gap-10"
  >
    <CountCard
      :countCardData="{
        count: electricityData[0].totals.electricity,
        title: 'Electricity Usage Total',
        data: electricityData[0].series[0].data
      }"
    />
  </div>

  <div
    v-if="electricityData.length"
    class="flex gap-5 justify-center"
  >
    <div class="flex flex-col gap-4 w-full">
      <ElectricityAreaChart
        :chartData="electricityData"
      />
    </div>
  </div>

  <div
    v-else
    class="text-center mt-5 text-gray-500"
  >
    No data available for selected filters.
  </div>

</div>
<div class="chart-section">

  <h1 class="text-3xl font-semibold text-center mb-3 mt-5 pt-5">
    Water Consumption -
    <span
      class="bg-gradient-to-t
      from-[#fd2b94]
      via-[#fba800]
      to-[#fd2b94]
      bg-clip-text
      text-transparent"
    >
      Daywise
    </span>
  </h1>

  <div
  v-if="waterConsumptionData.length"
  class="grid grid-cols-2 gap-6 justify-center max-w-[600px] mx-auto my-5"
>
  <CountCard
    :countCardData="{
      count: waterConsumptionData[0].totals.raw,
      title: 'RAW Water Total',
      data: waterConsumptionData[0].series[0].data
    }"
  />

  <CountCard
    :countCardData="{
      count: waterConsumptionData[0].totals.sweet,
      title: 'Sweet Water Total',
      data: waterConsumptionData[0].series[1].data
    }"
  />
</div>

  <div
    v-if="waterConsumptionData.length"
    class="flex gap-5 justify-center"
  >
    <div class="flex flex-col gap-4 w-full">

      <DashedLineChart
        :chartData="waterConsumptionData"
      />

    </div>
  </div>

  <div
    v-else
    class="text-center mt-5 text-gray-500"
  >
    No data available for selected filters.
  </div>

</div>
<div
  v-if="garbageCollectionDataFiltered.length > 0"
  class="ml-[10px] my-[20px] w-full h-[100px] flex gap-10"
>
  <CountCard
    :countCardData="{
      count: garbageCollectionDataFiltered[0].totals,
      title: 'Garbage Collection Total',
      data: garbageCollectionDataFiltered[0].capacities
    }"
  />
</div>

<div
  v-if="garbageCollectionDataFiltered.length > 0"
  class="flex gap-5 justify-center"
>
  <div class="flex flex-col gap-4 w-full">
    <LineTimeSeriesChart
      :chartData="garbageCollectionDataFiltered"
    />
  </div>
</div>
<div>
  <div>
    <h1 class="text-3xl font-semibold text-center mb-3 mt-5">
      Sewage Water Consumption -
      <span
        class="bg-gradient-to-t from-[#fd2b94] via-[#fba800] to-[#fd2b94] bg-clip-text text-transparent"
      >
        Daywise
      </span>
    </h1>
  </div>

  <!-- Total Card -->
  <div
    v-if="sewageWaterDataFiltered.length"
    class="ml-[10px] my-[20px] w-full h-[100px] flex gap-10"
  >
    <CountCard
      :countCardData="{
        count: sewageWaterDataFiltered[0].totals,
        title: 'Sewage Water Total (Ltrs)',
        data: sewageWaterDataFiltered[0].capacities
      }"
    />
  </div>

  <!-- Chart -->
  <div
    v-if="sewageWaterDataFiltered.length"
    class="flex gap-5 justify-center"
  >
    <div class="flex flex-col gap-4 w-full">
      <StepLineChart
        :chartData="sewageWaterDataFiltered"
      />
    </div>
  </div>

  <!-- No Data -->
  <div
    v-else
    class="text-center mt-5 text-gray-500"
  >
    No data available for selected filters.
  </div>
</div>
<div>
  <div>
    <h1 class="text-3xl font-semibold text-center mb-3 mt-5 pt-5">
      Gasoline Consumption -
      <span
        class="bg-gradient-to-t from-[#fd2b94] via-[#fba800] to-[#fd2b94] bg-clip-text text-transparent"
      >
        Daywise
      </span>
    </h1>
  </div>

  <!-- Summary Cards -->
  <div
    v-if="gasolineConsumptionFiltered.length"
    class="ml-[10px] my-[20px] w-full h-[100px] flex gap-10"
  >
    <CountCard
      :countCardData="{
        count: gasolineConsumptionFiltered[0].totals.gasoline91,
        title: 'Gasoline 91 Total',
        data: gasolineConsumptionFiltered[0].series[0].data
      }"
    />

    <CountCard
      :countCardData="{
        count: gasolineConsumptionFiltered[0].totals.diesel,
        title: 'Diesel Total',
        data: gasolineConsumptionFiltered[0].series[1].data
      }"
    />
  </div>

  <!-- Chart -->
  <div
    v-if="gasolineConsumptionFiltered.length"
    class="flex gap-5 justify-center"
  >
    <div class="flex flex-col gap-4 w-full">
      <StackedAreaChart
        :chartData="gasolineConsumptionFiltered"
      />
    </div>
  </div>

  <!-- No Data -->
  <div
    v-else
    class="text-center mt-5 text-gray-500"
  >
    No data available for selected filters.
  </div>
</div>
<div>
  <div>
    <h1 class="text-3xl font-semibold text-center mb-3 mt-5 pt-5">
      Safety and Environment
    </h1>
  </div>

  <div
  v-if="safetyEnvironmentDataFiltered.length"
  class="flex justify-center items-center gap-6 my-5 flex-wrap"
>
  <CountCard
    :countCardData="{
      count: safetyEnvironmentDataFiltered[0].totals.applicable,
      title: 'Applicable',
      data: safetyEnvironmentDataFiltered[0].applicable
    }"
  />

  <CountCard
    :countCardData="{
      count: safetyEnvironmentDataFiltered[0].totals.actual,
      title: 'Actual',
      data: safetyEnvironmentDataFiltered[0].actual
    }"
  />

  <CountCard
    :countCardData="{
      count: safetyEnvironmentDataFiltered[0].totals.percentage,
      title: 'Overall Rating (%)',
      data: safetyEnvironmentDataFiltered[0].percentage
    }"
  />
</div>
  <div
    v-if="safetyEnvironmentDataFiltered.length"
    class="flex justify-center"
  >
    <SafetyHeatMap
      :chartData="safetyEnvironmentDataFiltered"
    />
  </div>

  <div
    v-else
    class="text-center mt-5 text-gray-500"
  >
    No data available for selected filters.
  </div>
</div>
    </template>

  </div>
</template>


<script>
import { ref, onMounted,computed } from "vue"

import RadarChart from "@/components/charts/RadarChart.vue"
import BarChart from "@/components/charts/BarChart.vue"
import TestiMonialsCard from "@/components/charts/TestiMonialsCard.vue"
import awardLeft from "@/assets/icons/award-ceremony-left.png"
import awardRight from "@/assets/icons/award-ceremony-right.png"
import laundry from "@/assets/icons/laundry.png"
import DonutChart from "@/components/charts/DonutChart.vue"
import SlopeChart from "@/components/charts/SlopeChart.vue"
import TrainingScoreChart from "@/components/charts/TrainingScoreChart.vue"
import companyLogo from "@/assets/icons/CompanyLogo.png"
import RadialBarChart from "@/components/charts/RadialBarChart.vue"
import BulletChart from "@/components/charts/BulletChart.vue"
import LineLableChart from "@/components/charts/LineLableChart.vue"
import CountCard from "@/components/charts/CountCard.vue"
import SaudiNationalizationChart from "@/components/charts/SaudiNationalizationChart.vue"
import ManpowerRadial from "@/components/charts/ManpowerRadial.vue"
import PolarAreaChart from "@/components/charts/PolarAreaChart.vue"
import ElectricityAreaChart from "@/components/charts/ElectricityAreaChart.vue"
import DashedLineChart from "@/components/charts/DashedLineChart.vue"
import LineTimeSeriesChart from "@/components/charts/LineTimeSeriesChart.vue"
import StepLineChart from "@/components/charts/StepLineChart.vue"
import StackedAreaChart from "@/components/charts/StackedAreaChart.vue";
import SafetyHeatMap from "@/components/charts/SafetyHeatMap.vue";
export default {
  components: {
    RadarChart,
    BarChart,
    TestiMonialsCard,
    DonutChart,
    SlopeChart,
    TrainingScoreChart,
    RadialBarChart,
    BulletChart,
    LineLableChart,
    CountCard,
    SaudiNationalizationChart,
    ManpowerRadial,
    PolarAreaChart,
    ElectricityAreaChart,
    DashedLineChart,
    LineTimeSeriesChart,
    StepLineChart,
    StackedAreaChart,
     SafetyHeatMap,

  },

  setup() {
    const loading = ref(false)

    const kpiData = ref([])
    const residentData = ref([])
    const customerSatisfaction = ref([])
    const mealsData = ref([])
    const laundryData = ref([])
    const cateringLaundryData = ref([])
    const trainingOnData = ref([])
    const manpowerSaudiNationalData = ref([])
    const safetyEnvironmentData = ref([])
    const electricityData = ref([])
    const waterConsumptionData = ref([])
    const garbageCollectionDataFiltered = ref([])
    const sewageWaterDataFiltered = ref([]);
    const gasolineConsumptionFiltered = ref([]);
    const safetyEnvironmentDataFiltered = ref([]);
    const today = new Date()
    const activeDepartment = ref("Management & Overview")

    const maintenanceTab = ref("Catering & Laundry Services")
    const hrTab = ref("KPI Performance")
    const safetyTab = ref("Training On")
    const totalActivitiesData = ref([])
    const manpowerSummaryData = ref([])
    const manpowerDetailsData = ref([])
    const filters = ref({
      month: String(today.getMonth() + 1).padStart(2, "0"),
      year: String(today.getFullYear()),
      site: "PS01"
    })

    const months = [
      { label: "January", value: "01" },
      { label: "February", value: "02" },
      { label: "March", value: "03" },
      { label: "April", value: "04" },
      { label: "May", value: "05" },
      { label: "June", value: "06" },
      { label: "July", value: "07" },
      { label: "August", value: "08" },
      { label: "September", value: "09" },
      { label: "October", value: "10" },
      { label: "November", value: "11" },
      { label: "December", value: "12" }
    ]
    const selectedMonthLabel = computed(() => {
      const month = months.find(
        m => m.value === filters.value.month
      )

      return month ? month.label : ""
    })
    const years = [
      "2024",
      "2025",
      "2026",
      "2027",
      "2028",
      "2029",
      "2030"
    ]

    const sites = [
      "PS10",
      "PS06",
      "PS03",
      "PS01",
      "PRS1",
      "PS05"
    ]

    const fetchData = async () => {
      loading.value = true

      try {
        const params = new URLSearchParams()

        if (filters.value.month) {
          params.append("month", filters.value.month)
        }

        if (filters.value.year) {
          params.append("year", filters.value.year)
        }

        if (filters.value.site) {
          params.append("site", filters.value.site)
        }

        const res = await fetch(
          `/api/method/acgc.api.get_dashboard_data?${params.toString()}`,
          {
            method: "GET",
            credentials: "include"
          }
        )

        const data = await res.json()

        console.log("API RESPONSE:", data)

        if (data.exc || data.exception) {
          console.error("API Error:", data)

          kpiData.value = []
          residentData.value = []
          customerSatisfaction.value = []
          cateringLaundryData.value=[]
          trainingOnData.value=[]
          totalActivitiesData.value =[]
          manpowerSummaryData.value = []
          manpowerDetailsData.value = []
          manpowerSaudiNationalData.value =[]
          safetyEnvironmentData.value =[]
          electricityData.value =[]
          waterConsumptionData.value =[]
          garbageCollectionDataFiltered.value =[]
          sewageWaterDataFiltered.value =[]
          gasolineConsumptionFiltered.value =[]
          safetyEnvironmentDataFiltered.value =[]
          return
        }

        if (data.message) {
          kpiData.value =
            data.message.kpi || []

          residentData.value =
            data.message.resident_satisfaction || []

          customerSatisfaction.value =
            data.message.customer_satisfaction || []
          mealsData.value =
            data.message.meals || []

          laundryData.value =
            data.message.laundry || []
          cateringLaundryData.value =
            data.message.catering_laundry_services || []
          trainingOnData.value =
          data.message.training_on || []
          totalActivitiesData.value =
          data.message.total_activities || []
          manpowerSummaryData.value =
          data.message.manpower_summary || []

          manpowerDetailsData.value =
          data.message.manpower_details || []
          manpowerSaudiNationalData.value =
        data.message.manpower_saudi_national || []
        safetyEnvironmentData.value =
        data.message.safety_environment || []
        electricityData.value =
        data.message.electricity_consumption || []
        waterConsumptionData.value =
        data.message.water_consumption || []
        garbageCollectionDataFiltered.value =
        data.message.garbage_collection || []
        sewageWaterDataFiltered.value =
        data.message.sewage_water_consumption || [];
        gasolineConsumptionFiltered.value =
  data.message.gasoline_consumption || [];
  safetyEnvironmentDataFiltered.value =
  data.message.safety_environment_checklist || [];
        } else {
          kpiData.value = []
          residentData.value = []
          customerSatisfaction.value = []
          mealsData.value=[]
          laundryData.value=[]
          cateringLaundryData.value=[]
          trainingOnData.value=[]
          totalActivitiesData.value =[]
          manpowerSummaryData.value = []
          manpowerDetailsData.value = []
          manpowerSaudiNationalData.value =[]
          safetyEnvironmentData.value =[]
          electricityData.value =[]
          waterConsumptionData.value =[]
          garbageCollectionDataFiltered.value =[]
          sewageWaterDataFiltered.value =[]
          gasolineConsumptionFiltered.value =[]
          safetyEnvironmentDataFiltered.value =[]
        }

      } catch (err) {
        console.error("Fetch Error:", err)

        kpiData.value = []
        residentData.value = []
        customerSatisfaction.value = []
        mealsData.value=[]
        laundryData.value=[]
        cateringLaundryData.value=[]
        totalActivitiesData.value =[]
        manpowerSummaryData.value = []
        manpowerDetailsData.value = []
        manpowerSaudiNationalData.value ==[]
        safetyEnvironmentData.value =[]
        electricityData.value =[]
        waterConsumptionData.value =[]
        garbageCollectionDataFiltered.value =[]
        sewageWaterDataFiltered.value =[]
        gasolineConsumptionFiltered.value =[]
        safetyEnvironmentDataFiltered.value =[]
      } finally {
        loading.value = false
      }
    }

    const applyFilters = () => {
      fetchData()
    }

    onMounted(() => {
      fetchData()
    })

    return {
      loading,
      filters,
      months,
      years,
      sites,
      companyLogo,
      selectedMonthLabel,
      kpiData,
      residentData,
      customerSatisfaction,
      awardLeft,
      awardRight,
      laundry,      
      mealsData,
      laundryData,
      cateringLaundryData,
      trainingOnData,
      totalActivitiesData,
      manpowerSummaryData,
      manpowerDetailsData,
      manpowerSaudiNationalData,
      safetyEnvironmentData,
      electricityData,
      waterConsumptionData,
      garbageCollectionDataFiltered,
      sewageWaterDataFiltered,
      gasolineConsumptionFiltered,
      safetyEnvironmentDataFiltered,
      applyFilters
    }
  }
}
</script>

<style scoped>

.header-row{
  display:flex;
  justify-content:space-between;
  align-items:center;
  margin-bottom:20px;
}
.dashboard-header {
  display: flex;
  align-items: center;
  justify-content: space-between;

  background: #ffffff;

  padding: 24px 30px;

  margin-bottom: 24px;

  border-radius: 6px;

  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
}

.header-logo {
  width: 240px;
  display: flex;
  align-items: center;
}

.header-logo img {
  width: 220px;
  height: auto;
  object-fit: contain;
}

.header-title {
  flex: 1;
  text-align: center;
}

.header-title h1 {
  margin: 0;

  font-size: 26px;
  font-weight: 700;

  color: #000;
}

.header-title h2 {
  margin-top: 10px;

  font-size: 18px;
  font-weight: 600;

  color: #7d7d7d;
}

.header-filters {
  display: flex;
  align-items: center;
  gap: 14px;
}

.header-filters select {
  height: 42px;

  min-width: 100px;

  border: 1px solid #d8d8d8;
  border-radius: 8px;

  padding: 0 12px;

  background: #fff;

  font-size: 15px;
}

.header-filters button {
  height: 42px;

  padding: 0 24px;

  border: none;
  border-radius: 8px;

  background: #000;
  color: white;

  font-size: 15px;
  font-weight: 600;

  cursor: pointer;
}

.header-filters button:hover {
  opacity: 0.9;
}

@media (max-width: 1200px) {
  .dashboard-header {
    flex-direction: column;
    gap: 20px;
  }

  .header-title {
    order: 1;
  }

  .header-filters {
    justify-content: center;
    flex-wrap: wrap;
  }

  .header-logo {
    justify-content: center;
  }
}
.filters{
  display:flex;
  gap:10px;
}

.filters select{
  padding:6px 10px;
  border:1px solid #ddd;
  border-radius:6px;
}

.filters button{
  padding:6px 12px;
  background:#008ffb;
  color:white;
  border:none;
  border-radius:6px;
}

.chart-section{
  margin-top:30px;
}

.chart-title{
  text-align:center;
  margin-bottom:20px;
}

.empty{
  text-align:center;
  color:#666;
}

.spinner-wrapper{
  display:flex;
  flex-direction:column;
  justify-content:center;
  align-items:center;
  height:300px;
}

.spinner{
  width:40px;
  height:40px;
  border:4px solid #ddd;
  border-top:4px solid #008ffb;
  border-radius:50%;
  animation:spin 1s linear infinite;
}
.masonry {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
  margin-top: 30px;
}

@media (max-width: 1024px) {
  .masonry {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .masonry {
    grid-template-columns: repeat(1, 1fr);
  }
}
@keyframes spin{
  to{
    transform:rotate(360deg);
  }
}
.catering-title {
  text-align: center;
  font-size: 30px;
  font-weight: 600;
  margin-top: 40px;
}

.gradient-text {
  background: linear-gradient(
    to top,
    #fd2b94,
    #fba800,
    #fd2b94
  );
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}
.testimonial-header {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 40px;
  margin-top: 40px;
  margin-bottom: 40px;
}

.award-img {
  width: 80px;
  height: auto;
}

.header-content {
  text-align: center;
}

.resident-title {
  margin: 0;
  font-size: 64px;
  font-weight: 700;
  color: #000;
}

.resident-highlight {
  background: linear-gradient(
    to top,
    #fd2b94,
    #fba800,
    #fd2b94
  );
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.resident-subtitle {
  margin-top: 10px;
  color: #9ca3af;
  font-size: 24px;
}

@media (max-width: 768px) {

  .testimonial-header {
    gap: 15px;
  }

  .award-img {
    width: 50px;
  }

  .resident-title {
    font-size: 36px;
  }

  .resident-subtitle {
    font-size: 18px;
  }

}
.laundry-card {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 380px;
  height: 140px;
  margin: 80px auto 0;
  padding: 24px 30px;
  background: #fff;
  border: 1px solid #e5e7eb;
  border-radius: 14px;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
}

.laundry-left {
  display: flex;
  flex-direction: column;
}

.laundry-count-row {
  display: flex;
  align-items: center;
  gap: 10px;
}

.count-number {
  font-size: 42px;
  font-weight: 700;
  color: #000;
  margin: 0;
  line-height: 1;
}

.trip-label {
  padding: 4px 10px;
  font-size: 18px;
  font-weight: 600;
  color: #fff;
  border-radius: 4px;
  background: linear-gradient(
    90deg,
    #232f3e,
    #fba800
  );
}

.laundry-text {
  margin-top: 12px;
  font-size: 16px;
  color: #000;
}

.laundry-icon {
  width: 80px;
  height: 80px;
  object-fit: contain;
}
.meals-laundry-section{
  display:flex;
  gap:40px;
  margin-top:40px;
}

.meals-container,
.laundry-container{
  flex:1;
}
</style>


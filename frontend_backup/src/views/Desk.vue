<template>
  <div class="dashboard">

    <!-- Header -->
    <div class="header">
      <img src="/logo.png" class="logo" />

      <div>
        <h1>Monthly Progress Observation and Analysis - May 2026</h1>
        <h2>7006 - East West Residential Compound for PS10</h2>
      </div>

      <div class="filters">
        <select>
          <option>May</option>
        </select>

        <select>
          <option>2026</option>
        </select>

        <select>
          <option>PS10</option>
        </select>

        <button>Filter</button>
      </div>
    </div>

    <!-- Body -->
    <div class="content">

      <!-- Left Menu -->
      <div class="sidebar">
        <button>Management & Overview</button>
        <button>Maintenance</button>
        <button>HR</button>
        <button>Safety, Health & Environment</button>
        <button>Operations</button>
      </div>

      <!-- Main -->
      <div class="main">

        <h1>Organisation Chart - Site Management</h1>

        <div class="org-chart">

          <div class="manager">
            Facility Manager
          </div>

          <div class="row">

            <div class="card">
              General Administration
            </div>

            <div class="card">
              Facility Engineer
            </div>

            <div class="card">
              HSE Department
            </div>

          </div>

        </div>

      </div>

    </div>

  </div>
</template>

<style scoped>

.dashboard{
  padding:20px;
  background:#f5f5f5;
}

.header{
  display:flex;
  justify-content:space-between;
  align-items:center;
  background:white;
  padding:20px;
}

.logo{
  width:80px;
}

.content{
  display:flex;
  margin-top:20px;
}

.sidebar{
  width:250px;
  display:flex;
  flex-direction:column;
  gap:10px;
}

.sidebar button{
  padding:15px;
  text-align:left;
}

.main{
  flex:1;
  background:white;
  margin-left:20px;
  padding:20px;
}

.manager{
  width:200px;
  margin:auto;
  background:#2d5fa8;
  color:white;
  padding:10px;
  text-align:center;
}

.row{
  display:flex;
  justify-content:center;
  gap:30px;
  margin-top:50px;
}

.card{
  width:200px;
  background:#e8eef7;
  padding:20px;
  text-align:center;
  border:1px solid #ccc;
}

</style>
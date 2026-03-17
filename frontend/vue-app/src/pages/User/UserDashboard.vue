<template>
  <div class="container-fluid py-4 bg-light min-vh-100">
    <!-- Header Section -->
    <div class="row mb-4">
      <div class="col-12">
        <div class="d-flex justify-content-between align-items-center bg-white rounded-4 shadow-sm p-4 mb-4">
          <div>
            <h2 class="mb-1 fw-bold text-primary">Dashboard Overview</h2>
            <p class="text-muted mb-0">Welcome back! Here's your parking activity summary</p>
          </div>
          <button class="btn btn-primary fw-semibold px-4 py-2 rounded-3 shadow-sm" @click="triggerExport">
            <i class="fas fa-download me-2"></i>📤 Export Data
          </button>
        </div>
      </div>
    </div>

    <!-- Summary Cards -->
    <div class="row mb-5 g-4">
      <div class="col-lg-3 col-md-6">
        <div class="card stats-card border-0 shadow-sm rounded-4 h-100 gradient-blue">
          <div class="card-body text-center p-4">
            <div class="stats-icon mb-3">
              <i class="fas fa-calendar-check text-white"></i>
            </div>
            <h6 class="text-white-50 mb-2 fw-normal">Total Bookings</h6>
            <h2 class="text-white fw-bold mb-0">{{ totalBookings }}</h2>
          </div>
        </div>
      </div>

      <div class="col-lg-3 col-md-6">
        <div class="card stats-card border-0 shadow-sm rounded-4 h-100 gradient-green">
          <div class="card-body text-center p-4">
            <div class="stats-icon mb-3">
              <i class="fas fa-clock text-white"></i>
            </div>
            <h6 class="text-white-50 mb-2 fw-normal">Active Bookings</h6>
            <h2 class="text-white fw-bold mb-0">{{ activeBookings }}</h2>
          </div>
        </div>
      </div>

      <div class="col-lg-3 col-md-6">
        <div class="card stats-card border-0 shadow-sm rounded-4 h-100 gradient-purple">
          <div class="card-body text-center p-4">
            <div class="stats-icon mb-3">
              <i class="fas fa-rupee-sign text-white"></i>
            </div>
            <h6 class="text-white-50 mb-2 fw-normal">Total Spent</h6>
            <h2 class="text-white fw-bold mb-0">₹{{ totalSpent }}</h2>
          </div>
        </div>
      </div>

      <div class="col-lg-3 col-md-6">
        <div class="card stats-card border-0 shadow-sm rounded-4 h-100 gradient-orange">
          <div class="card-body text-center p-4">
            <div class="stats-icon mb-3">
              <i class="fas fa-star text-white"></i>
            </div>
            <h6 class="text-white-50 mb-2 fw-normal">Favorite Lot</h6>
            <h2 class="text-white fw-bold mb-0">{{ mostFrequentLot || 'N/A' }}</h2>
          </div>
        </div>
      </div>
    </div>

    <!-- Secondary Stats -->
    <div class="row mb-5 g-4">
      <div class="col-md-6">
        <div class="card border-0 shadow-sm rounded-4 h-100">
          <div class="card-body text-center p-4">
            <div class="mb-3">
              <i class="fas fa-chart-line text-primary" style="font-size: 2rem;"></i>
            </div>
            <h6 class="text-muted mb-2">Most Frequently Booked</h6>
            <h4 class="text-dark fw-bold mb-0">{{ mostFrequentLot || 'N/A' }}</h4>
          </div>
        </div>
      </div>
      <div class="col-md-6">
        <div class="card border-0 shadow-sm rounded-4 h-100">
          <div class="card-body text-center p-4">
            <div class="mb-3">
              <i class="fas fa-coins text-warning" style="font-size: 2rem;"></i>
            </div>
            <h6 class="text-muted mb-2">Highest Spending Lot</h6>
            <h4 class="text-dark fw-bold mb-0">{{ mostSpentLot || 'N/A' }}</h4>
          </div>
        </div>
      </div>
    </div>

    <!-- Charts Section -->
    <div class="row g-4">
      <!-- Booking Activity Chart -->
      <div class="col-xl-8 col-lg-7">
        <div class="card border-0 shadow-sm rounded-4 h-100">
          <div class="card-header bg-transparent border-0 p-4 pb-0">
            <div class="d-flex align-items-center">
              <div class="chart-icon me-3">
                <i class="fas fa-chart-area text-primary"></i>
              </div>
              <div>
                <h5 class="mb-1 fw-bold text-primary">Booking Activity</h5>
                <small class="text-muted">Last 7 days trend</small>
              </div>
            </div>
          </div>
          <div class="card-body p-4">
            <canvas id="userBookingChart"></canvas>
          </div>
        </div>
      </div>

      <!-- Overall Spending Pie Chart -->
      <div class="col-xl-4 col-lg-5">
        <div class="card border-0 shadow-sm rounded-4 h-100">
          <div class="card-header bg-transparent border-0 p-4 pb-0">
            <div class="d-flex align-items-center">
              <div class="chart-icon me-3">
                <i class="fas fa-chart-pie text-success"></i>
              </div>
              <div>
                <h5 class="mb-1 fw-bold text-success">Spending Distribution</h5>
                <small class="text-muted">Total spending by lot</small>
              </div>
            </div>
          </div>
          <div class="card-body p-4">
            <canvas id="overallSpendingChart"></canvas>
          </div>
        </div>
      </div>

      <!-- Weekly Spending Chart -->
      <div class="col-12">
        <div class="card border-0 shadow-sm rounded-4">
          <div class="card-header bg-transparent border-0 p-4 pb-0">
            <div class="d-flex align-items-center">
              <div class="chart-icon me-3">
                <i class="fas fa-chart-bar text-warning"></i>
              </div>
              <div>
                <h5 class="mb-1 fw-bold text-warning">Weekly Spending Analysis</h5>
                <small class="text-muted">Current week spending breakdown by parking lot</small>
              </div>
            </div>
          </div>
          <div class="card-body p-4">
            <canvas id="weeklySpendingChart" style="max-height: 350px;"></canvas>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>






<script src="./UserDashboard.script.js"></script>
<style scoped src="./UserDashboard.style.css"></style>
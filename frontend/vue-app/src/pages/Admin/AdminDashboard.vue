<template>
  <div class="container-fluid py-4 bg-light min-vh-100">
    <!-- Header Section -->
    <div class="row mb-4">
      <div class="col-12">
        <div class="d-flex justify-content-between align-items-center bg-white rounded-4 shadow-sm p-4 mb-4">
          <div>
            <h2 class="mb-1 fw-bold text-primary">Admin Dashboard</h2>
            <p class="text-muted mb-0">Monitor and manage your parking system efficiently</p>
          </div>
   
        </div>
      </div>
    </div>

    <!-- Summary Cards -->
    <div class="row mb-5 g-4">
      <div class="col-lg-3 col-md-6">
        <div class="card stats-card border-0 shadow-sm rounded-4 h-100 gradient-green">
          <div class="card-body text-center p-4">
            <div class="stats-icon mb-3">
              <i class="fas fa-users text-white"></i>
            </div>
            <h6 class="text-white-50 mb-2 fw-normal">Registered Users</h6>
            <h2 class="text-white fw-bold mb-0">{{ totalUsers }}</h2>
          </div>
        </div>
      </div>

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
        <div class="card stats-card border-0 shadow-sm rounded-4 h-100 gradient-orange">
          <div class="card-body text-center p-4">
            <div class="stats-icon mb-3">
              <i class="fas fa-building text-white"></i>
            </div>
            <h6 class="text-white-50 mb-2 fw-normal">Active Parking Lots</h6>
            <h2 class="text-white fw-bold mb-0">{{ total_active_lots }}</h2>
          </div>
        </div>
      </div>


      <div class="col-lg-3 col-md-6">
        <div class="card stats-card border-0 shadow-sm rounded-4 h-100 gradient-purple">
          <div class="card-body text-center p-4">
            <div class="stats-icon mb-3">
              <i class="fas fa-clock text-white"></i>
            </div>
            <h6 class="text-white-50 mb-2 fw-normal">Active Bookings</h6>
            <h2 class="text-white fw-bold mb-0">{{ activeBookings }}</h2>
          </div>
        </div>
      </div>
    </div>

    <!-- Secondary Stats -->
<div class="row row-cols-1 row-cols-md-3 g-4 mb-5">
  <div class="col">
    <div class="card border-0 shadow-sm rounded-4 h-100">
      <div class="card-body text-center p-4">
        <div class="mb-3">
          <i class="fas fa-chart-line text-primary" style="font-size: 2rem;"></i>
        </div>
        <h6 class="text-muted mb-2">Total Slots Available</h6>
        <h4 class="text-dark fw-bold mb-0">{{ total_slots }}</h4>
      </div>
    </div>
  </div>

  <div class="col">
    <div class="card border-0 shadow-sm rounded-4 h-100">
      <div class="card-body text-center p-4">
        <div class="mb-3">
          <i class="bi bi-trash3 text-primary" style="font-size: 2rem;"></i>
        </div>
        <h6 class="text-muted mb-2">Deleted Parking Lots</h6>
        <h4 class="text-dark fw-bold mb-0">{{ totalLots - total_active_lots }}</h4>
      </div>
    </div>
  </div>

  <div class="col">
    <div class="card border-0 shadow-sm rounded-4 h-100">
      <div class="card-body text-center p-4">
        <div class="mb-3">
          <i class="fas fa-ban text-danger" style="font-size: 2rem;"></i>
        </div>
        <h6 class="text-muted mb-2">Expired Bookings</h6>
        <h4 class="text-dark fw-bold mb-0">{{ expiredBookings }}</h4>
      </div>
    </div>
  </div>
</div>


    <!-- Charts Section -->
    <div class="row g-4">
      <!-- Monthly Revenue Chart -->
      <div class="col-xl-8 col-lg-7">
        <div class="card border-0 shadow-sm rounded-4 h-100">
          <div class="card-header bg-transparent border-0 p-4 pb-0">
            <div class="d-flex align-items-center">
              <div class="chart-icon me-3">
                <i class="fas fa-chart-area text-primary"></i>
              </div>
              <div>
                <h5 class="mb-1 fw-bold text-primary">Monthly Revenue</h5>
                <small class="text-muted">Weekly revenue trend analysis</small>
              </div>
            </div>
          </div>
          <div class="card-body p-4">
            <canvas id="revenueChart"></canvas>
          </div>
        </div>
      </div>

      <!-- Slot Occupancy Pie Chart -->
      <div class="col-xl-4 col-lg-5">
        <div class="card border-0 shadow-sm rounded-4 h-100">
          <div class="card-header bg-transparent border-0 p-4 pb-0">
            <div class="d-flex align-items-center">
              <div class="chart-icon me-3">
                <i class="fas fa-chart-pie text-success"></i>
              </div>
              <div>
                <h5 class="mb-1 fw-bold text-success">Slot Occupancy</h5>
                <small class="text-muted">Current occupancy status</small>
              </div>
            </div>
          </div>
          <div class="card-body p-4">
            <canvas id="slotPieChart"></canvas>
          </div>
        </div>
      </div>

      <!-- Daily Bookings Chart -->
      <div class="col-xl-6 col-lg-6">
        <div class="card border-0 shadow-sm rounded-4">
          <div class="card-header bg-transparent border-0 p-4 pb-0">
            <div class="d-flex align-items-center">
              <div class="chart-icon me-3">
                <i class="fas fa-chart-bar text-warning"></i>
              </div>
              <div>
                <h5 class="mb-1 fw-bold text-warning">Daily Bookings</h5>
                <small class="text-muted">Daily booking trends</small>
              </div>
            </div>
          </div>
          <div class="card-body p-4">
            <canvas id="bookingsChart" style="max-height: 350px;"></canvas>
          </div>
        </div>
      </div>

      <!-- Bookings by Lot Chart -->
      <div class="col-xl-6 col-lg-6">
        <div class="card border-0 shadow-sm rounded-4">
          <div class="card-header bg-transparent border-0 p-4 pb-0">
            <div class="d-flex align-items-center">
              <div class="chart-icon me-3">
                <i class="fas fa-building text-danger"></i>
              </div>
              <div>
                <h5 class="mb-1 fw-bold text-danger">Bookings by Lot</h5>
                <small class="text-muted">Performance by parking lots</small>
              </div>
            </div>
          </div>
          <div class="card-body p-4">
            <canvas id="bookingsByLotChart" style="max-height: 350px;"></canvas>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios';
import Chart from 'chart.js/auto';

const colorPalette = {
  primary: '#6366f1',
  primaryLight: 'rgba(99, 102, 241, 0.1)',
  primaryGradient: 'linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%)',
  success: '#10b981',
  successLight: 'rgba(16, 185, 129, 0.1)',
  successGradient: 'linear-gradient(135deg, #10b981 0%, #059669 100%)',
  warning: '#f59e0b',
  warningLight: 'rgba(245, 158, 11, 0.1)',
  warningGradient: 'linear-gradient(135deg, #f59e0b 0%, #d97706 100%)',
  info: '#06b6d4',
  infoLight: 'rgba(6, 182, 212, 0.1)',
  purple: '#8b5cf6',
  purpleLight: 'rgba(139, 92, 246, 0.1)',
  danger: '#ef4444',
  chartColors: ['#6366f1', '#10b981', '#f59e0b', '#8b5cf6', '#06b6d4', '#ef4444', '#84cc16', '#f97316'],
  chartGradients: ['rgba(99, 102, 241, 0.8)', 'rgba(16, 185, 129, 0.8)', 'rgba(245, 158, 11, 0.8)', 'rgba(139, 92, 246, 0.8)', 'rgba(6, 182, 212, 0.8)', 'rgba(239, 68, 68, 0.8)', 'rgba(132, 204, 22, 0.8)', 'rgba(249, 115, 22, 0.8)']
};

export default {
  name: 'AdminDashboard',
  data() {
    return {
      totalUsers: 0,
      totalBookings: 0,
      totalLots: 0,
      total_active_lots:0,
      activeBookings: 0,
      expiredBookings: 0,
      total_slots:0
    };
  },
  async mounted() {
    try {
      const res = await axios.get('http://localhost:5000/admin/api/dashboard/summary');
      const summary = res.data;

      this.totalUsers = summary.total_users;
      this.totalBookings = summary.total_bookings;
      this.totalLots = summary.total_lots;
      this.activeBookings = summary.active_bookings;
      this.expiredBookings = summary.expired_bookings;
      this.total_slots=summary.total_slots;
      this.total_active_lots=summary.total_active_lots;
      this.renderCharts(summary);
    } catch (err) {
      console.error(err);
    }
  },
  methods: {
    renderCharts(summary) {
      const days = summary.revenue_per_day.map(r => {
        const date = new Date(r.day);
        return date.toLocaleDateString('en-GB', { weekday: 'short', day: 'numeric' });
      });
      const revenues = summary.revenue_per_day.map(r => r.revenue);
      const bookingsDaily = summary.revenue_per_day.map(r => r.bookings);

      // Revenue Chart
      const ctx1 = document.getElementById('revenueChart').getContext('2d');
      const gradient1 = ctx1.createLinearGradient(0, 0, 0, 300);
      gradient1.addColorStop(0, colorPalette.primaryLight);
      gradient1.addColorStop(1, 'rgba(99, 102, 241, 0.02)');

      new Chart(ctx1, {
        type: 'line',
        data: {
          labels: days,
          datasets: [{
            label: 'Weekly Revenue (₹)',
            data: revenues,
            backgroundColor: gradient1,
            borderColor: colorPalette.primary,
            borderWidth: 3,
            tension: 0.4,
            fill: true,
            pointBackgroundColor: colorPalette.primary,
            pointBorderColor: '#ffffff',
            pointBorderWidth: 2,
            pointRadius: 6,
            pointHoverRadius: 8
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false },
            tooltip: {
              backgroundColor: 'rgba(0, 0, 0, 0.8)',
              titleColor: '#ffffff',
              bodyColor: '#ffffff',
              borderColor: colorPalette.primary,
              borderWidth: 1,
              cornerRadius: 8,
              callbacks: {
                label: (ctx) => `Revenue: ₹${ctx.parsed.y}`
              }
            }
          },
          scales: {
            x: {
              grid: { display: false },
              border: { display: false },
              ticks: { color: '#6b7280', font: { size: 12 } }
            },
            y: {
              beginAtZero: true,
              grid: {
                color: 'rgba(0, 0, 0, 0.05)',
                borderDash: [5, 5]
              },
              border: { display: false },
              ticks: {
                color: '#6b7280',
                font: { size: 12 },
                callback: (value) => '₹' + value
              }
            }
          }
        }
      });

      // Slot Occupancy Pie Chart
      const occupied = summary.occupied_slots;
      const available = summary.total_slots - occupied;

      new Chart(document.getElementById('slotPieChart'), {
        type: 'doughnut',
        data: {
          labels: ['Occupied', 'Available'],
          datasets: [{
            data: [occupied, available],
            backgroundColor: [colorPalette.danger, colorPalette.success],
            borderColor: '#ffffff',
            borderWidth: 3,
            hoverBorderWidth: 4,
            hoverOffset: 8
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          cutout: '60%',
          plugins: {
            legend: {
              position: 'bottom',
              labels: {
                padding: 20,
                usePointStyle: true,
                font: { size: 12 },
                color: '#6b7280'
              }
            },
            tooltip: {
              backgroundColor: 'rgba(0, 0, 0, 0.8)',
              titleColor: '#ffffff',
              bodyColor: '#ffffff',
              borderColor: colorPalette.success,
              borderWidth: 1,
              cornerRadius: 8,
              callbacks: {
                label: (ctx) => `${ctx.label}: ${ctx.parsed} slots`
              }
            }
          }
        }
      });

      // Daily Bookings Chart
      const ctx3 = document.getElementById('bookingsChart').getContext('2d');
      new Chart(ctx3, {
        type: 'bar',
        data: {
          labels: days,
          datasets: [{
            label: 'Bookings',
            data: bookingsDaily,
            backgroundColor: colorPalette.chartGradients[1],
            borderColor: colorPalette.success,
            borderWidth: 2,
            borderRadius: 8,
            borderSkipped: false,
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false },
            tooltip: {
              backgroundColor: 'rgba(0, 0, 0, 0.8)',
              titleColor: '#ffffff',
              bodyColor: '#ffffff',
              borderColor: colorPalette.warning,
              borderWidth: 1,
              cornerRadius: 8,
              callbacks: {
                label: (ctx) => `Bookings: ${ctx.parsed.y}`
              }
            }
          },
          scales: {
            x: {
              grid: { display: false },
              border: { display: false },
              ticks: { color: '#6b7280', font: { size: 12 } }
            },
            y: {
              beginAtZero: true,
              grid: {
                color: 'rgba(0, 0, 0, 0.05)',
                borderDash: [5, 5]
              },
              border: { display: false },
              ticks: { color: '#6b7280', font: { size: 12 } }
            }
          }
        }
      });

      // Bookings by Lot Chart
      const lotLabels = summary.bookings_by_lot.map(x => x.lot);
      const lotCounts = summary.bookings_by_lot.map(x => x.count);

      const ctx4 = document.getElementById('bookingsByLotChart').getContext('2d');
      new Chart(ctx4, {
        type: 'bar',
        data: {
          labels: lotLabels,
          datasets: [{
            label: 'Bookings by Lot',
            data: lotCounts,
            backgroundColor: colorPalette.chartGradients.slice(0, lotLabels.length),
            borderColor: colorPalette.chartColors.slice(0, lotLabels.length),
            borderWidth: 2,
            borderRadius: 8,
            borderSkipped: false,
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false },
            tooltip: {
              backgroundColor: 'rgba(0, 0, 0, 0.8)',
              titleColor: '#ffffff',
              bodyColor: '#ffffff',
              borderColor: colorPalette.danger,
              borderWidth: 1,
              cornerRadius: 8,
              callbacks: {
                label: (ctx) => `Bookings: ${ctx.parsed.y}`
              }
            }
          },
          scales: {
            x: {
              grid: { display: false },
              border: { display: false },
              ticks: { color: '#6b7280', font: { size: 12 } }
            },
            y: {
              beginAtZero: true,
              grid: {
                color: 'rgba(0, 0, 0, 0.05)',
                borderDash: [5, 5]
              },
              border: { display: false },
              ticks: { color: '#6b7280', font: { size: 12 } }
            }
          }
        }
      });
    }
  }
};
</script>

<style scoped>
.stats-card {
  transition: all 0.3s ease;
  overflow: hidden;
  position: relative;
}

.stats-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: linear-gradient(135deg, rgba(255,255,255,0.1) 0%, rgba(255,255,255,0.05) 100%);
  pointer-events: none;
}

.stats-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 20px 40px rgba(0,0,0,0.1) !important;
}

.gradient-blue {
  background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
}

.gradient-green {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
}

.gradient-purple {
  background: linear-gradient(135deg, #8b5cf6 0%, #7c3aed 100%);
}

.gradient-orange {
  background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
}

.stats-icon {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto;
  font-size: 1.5rem;
  backdrop-filter: blur(10px);
}

.chart-icon {
  width: 40px;
  height: 40px;
  border-radius: 12px;
  background: rgba(99, 102, 241, 0.1);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
}

.card {
  transition: all 0.3s ease;
  backdrop-filter: blur(10px);
}

.card:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 30px rgba(0,0,0,0.1) !important;
}

canvas {
  max-height: 300px;
}

.bg-light {
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%) !important;
}

.card-header {
  border-bottom: 1px solid rgba(0,0,0,0.05) !important;
}

/* Custom scrollbar for better aesthetics */
::-webkit-scrollbar {
  width: 6px;
}

::-webkit-scrollbar-track {
  background: #f1f1f1;
  border-radius: 10px;
}

::-webkit-scrollbar-thumb {
  background: #6366f1;
  border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
  background: #5855eb;
}

/* Responsive adjustments */
@media (max-width: 768px) {
  .stats-card {
    margin-bottom: 1rem;
  }
  
  .card-body {
    padding: 1.5rem !important;
  }
  
  .stats-icon {
    width: 50px;
    height: 50px;
    font-size: 1.25rem;
  }
}
</style>
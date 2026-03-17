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
  chartColors: ['#6366f1', '#10b981', '#f59e0b', '#8b5cf6', '#06b6d4', '#ef4444', '#84cc16', '#f97316'],
  chartGradients: ['rgba(99, 102, 241, 0.8)', 'rgba(16, 185, 129, 0.8)', 'rgba(245, 158, 11, 0.8)', 'rgba(139, 92, 246, 0.8)', 'rgba(6, 182, 212, 0.8)', 'rgba(239, 68, 68, 0.8)', 'rgba(132, 204, 22, 0.8)', 'rgba(249, 115, 22, 0.8)']
};

export default {
  name: 'UserDashboard',
  data() {
    return {
      totalBookings: 0,
      activeBookings: 0,
      totalSpent: 0,
      bookingActivity: [],
      weeklySpending: [],
      overallSpending: [],
      mostSpentLot: '',
      mostFrequentLot: ''
    };
  },

  computed: {
    username() {
      return this.$route.params.username;
    }
  },

  async mounted() {
    const token = localStorage.getItem('jwt_token');
    if (!token) {
      this.$router.push('/login');
      return;
    }

    const baseUrl = import.meta.env.VITE_API_BASE_URL;
    try {
      const response = await axios.get(`${baseUrl}/user/api/dashboard`, {
        headers: { Authorization: `Bearer ${token}` }
      });

      const data = response.data;
      this.totalBookings = data.total_bookings;
      this.activeBookings = data.active_bookings;
      this.totalSpent = data.total_spent;
      this.bookingActivity = data.bookings_per_day;
      this.weeklySpending = data.weekly_spending_by_lot;
      this.overallSpending = data.spending_by_lot;
      this.mostSpentLot = data.most_spent_lot;
      this.mostFrequentLot = data.most_frequent_lot;

      this.renderCharts();
    } catch (error) {
      console.error('Dashboard load failed:', error);
      alert('Failed to load dashboard. Please try again.');
    }
  },

  methods: {
    logout() {
      localStorage.removeItem('jwt_token');
      this.$router.push('/login');
    },

    renderCharts() {
  // Use the weekday and day_num from backend instead of parsing date
  const days = this.bookingActivity.map(b => `${b.weekday} ${b.day_num}`);
  const counts = this.bookingActivity.map(b => b.count);

  const ctx1 = document.getElementById('userBookingChart').getContext('2d');
  const gradient1 = ctx1.createLinearGradient(0, 0, 0, 300);
  gradient1.addColorStop(0, colorPalette.primaryLight);
  gradient1.addColorStop(1, 'rgba(99, 102, 241, 0.02)');

  new Chart(ctx1, {
    type: 'line',
    data: {
      labels: days,
      datasets: [{
        label: 'Bookings',
        data: counts,
        borderColor: colorPalette.primary,
        backgroundColor: gradient1,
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

  const ctx2 = document.getElementById('weeklySpendingChart').getContext('2d');
  new Chart(ctx2, {
    type: 'bar',
    data: {
      labels: this.weeklySpending.map(x => x.lot),
      datasets: [{
        label: '₹ This Week',
        data: this.weeklySpending.map(x => x.amount),
        backgroundColor: colorPalette.chartGradients.slice(0, this.weeklySpending.length),
        borderColor: colorPalette.chartColors.slice(0, this.weeklySpending.length),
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
            label: (ctx) => `₹ ${ctx.parsed.y}`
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

  new Chart(document.getElementById('overallSpendingChart'), {
    type: 'doughnut',
    data: {
      labels: this.overallSpending.map(x => x.lot),
      datasets: [{
        label: 'Total ₹ Spent',
        data: this.overallSpending.map(x => x.amount),
        backgroundColor: colorPalette.chartColors.slice(0, this.overallSpending.length),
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
            label: (ctx) => `${ctx.label}: ₹ ${ctx.parsed}`
          }
        }
      }
    }
  });
},

    triggerExport() {
      alert("Your data is being generated. You will be alerted once it's ready.");
      const baseUrl = import.meta.env.VITE_API_BASE_URL;

      axios.post(`${baseUrl}/user/api/export`, {}, {
        headers: {
          Authorization: `Bearer ${localStorage.getItem('jwt_token')}`
        }
      }).then(res => {
        const taskId = res.data.task_id;
        if (taskId) {
          this.pollExportStatus(taskId);
        }
      }).catch(err => {
        console.error("Export failed", err);
        alert("Failed to start export.");
      });
    },

    pollExportStatus(taskId) {
      const baseUrl = import.meta.env.VITE_API_BASE_URL;
      const interval = setInterval(() => {
        axios.get(`${baseUrl}/user/api/export/status/${taskId}`, {
          headers: {
            Authorization: `Bearer ${localStorage.getItem('jwt_token')}`
          }
        }).then(res => {
          const data = res.data;
          if (data.status === "SUCCESS") {
            clearInterval(interval);
            alert("Your data is ready. Click OK to download.");
            window.location.href = `${baseUrl}/user/api/export/download/${data.filename}`;
          } else if (data.status === "FAILURE") {
            clearInterval(interval);
            alert("Export failed. Please try again.");
          }
        });
      }, 3000);
    }
  }
};

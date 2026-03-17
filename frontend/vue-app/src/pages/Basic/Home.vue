<template>
  <!-- Carousel Section -->
  <div class="mt-0 pt-0">
    <div id="carouselExample" class="carousel slide mb-5" data-bs-ride="carousel">
      <div class="carousel-inner rounded-0 overflow-hidden">
        <div class="carousel-item active">
          <img src="/images/carPark.png" class="d-block w-100 object-fit-cover" alt="Parking Image 1" />
        </div>
        <div class="carousel-item">
          <img src="/images/carpark2.jpg" class="d-block w-100 object-fit-cover" alt="Parking Image 2" />
        </div>
      </div>

      <button class="carousel-control-prev custom-arrow" type="button" data-bs-target="#carouselExample" data-bs-slide="prev">
        <span class="carousel-control-prev-icon custom-arrow-icon" aria-hidden="true"></span>
        <span class="visually-hidden">Previous</span>
      </button>
      <button class="carousel-control-next custom-arrow" type="button" data-bs-target="#carouselExample" data-bs-slide="next">
        <span class="carousel-control-next-icon custom-arrow-icon" aria-hidden="true"></span>
        <span class="visually-hidden">Next</span>
      </button>
    </div>
  </div>

  <!-- Welcome Section -->
  <div class="container text-center my-5">
    <h1 class="fw-bold text-primary display-5 mb-3">Welcome to VPS – Your Smart Parking Companion</h1>
    <p class="lead text-secondary mb-5">
      Discover, reserve, and manage your 4-wheeler parking effortlessly. Powerfully built for both drivers and administrators.
    </p>

    <!-- Stats Section -->
    <div v-if="loading" class="text-muted mb-5">Loading stats...</div>
    <div v-else class="row justify-content-center mb-5">
      <div class="col-md-3 mb-3">
        <div class="shadow-sm border rounded-3 py-4 bg-white">
          <h3 class="text-primary fw-bold mb-0">{{ stats.users.toLocaleString() }}</h3>
          <p class="text-muted mb-0">Total Users</p>
        </div>
      </div>
      <div class="col-md-3 mb-3">
        <div class="shadow-sm border rounded-3 py-4 bg-white">
          <h3 class="text-primary fw-bold mb-0">{{ stats.bookings.toLocaleString() }}</h3>
          <p class="text-muted mb-0">Spots Booked</p>
        </div>
      </div>
      <div class="col-md-3 mb-3">
        <div class="shadow-sm border rounded-3 py-4 bg-white">
          <h3 class="text-primary fw-bold mb-0">{{ stats.lots }}</h3>
          <p class="text-muted mb-0">Active Parking Lots</p>
        </div>
      </div>
    </div>

    <!-- Feature Highlights -->
    <div class="container my-5">
      <h2 class="text-center text-primary mb-5 fw-bold">Why Choose Our Parking Solution?</h2>

      <div class="row align-items-center mb-5">
        <div class="col-md-6 mb-4">
          <div class="feature-content">
            <div class="feature-icon">🅿️</div>
            <h4 class="feature-title">Instant Spot Booking</h4>
            <p class="feature-description">Say goodbye to circling for parking. Book your spot in seconds and enjoy a stress-free arrival every time.</p>
          </div>
        </div>
        <div class="col-md-6 mb-4">
          <div class="feature-image">
            <img src="/images/res.jpg" class="img-fluid" alt="Booking Feature" />
          </div>
        </div>
      </div>

      <div class="row align-items-center mb-5">
        <div class="col-md-6 order-md-2 mb-4">
          <div class="feature-content">
            <div class="feature-icon">📊</div>
            <h4 class="feature-title">Powerful Admin Dashboard</h4>
            <p class="feature-description">Manage your entire parking network with ease—monitor usage, update rates, and export detailed reports in one click.</p>
          </div>
        </div>
        <div class="col-md-6 order-md-1 mb-4">
          <div class="feature-image">
            <img src="/images/adDash.jpg" class="img-fluid" alt="Admin Dashboard Feature" />
          </div>
        </div>
      </div>

      <div class="row align-items-center mb-5">
        <div class="col-md-6 mb-4">
          <div class="feature-content">
            <div class="feature-icon">📍</div>
            <h4 class="feature-title">Smart Location Discovery</h4>
            <p class="feature-description">Using GPS, our system instantly surfaces the nearest available parking options—right when and where you need them.</p>
          </div>
        </div>
        <div class="col-md-6 mb-4">
          <div class="feature-image">
            <img src="/images/lr.jpg" class="img-fluid" alt="Location Feature" />
          </div>
        </div>
      </div>
    </div>

    <!-- CTA -->
    <div class="mt-5">
      <router-link to="/register" class="btn btn-primary btn-lg px-4 py-2">
        Join VPS Today
      </router-link>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'HomePage',
  data() {
    return {
      stats: {
        users: 0,
        bookings: 0,
        lots: 0
      },
      loading: true
    };
  },
  mounted() {
    axios.get('/api/stats')
      .then(response => {
        this.stats = response.data;
      })
      .catch(err => {
        console.error('Failed to load stats:', err);
      })
      .finally(() => {
        this.loading = false;
      });
  }
};
</script>

<style scoped>
.object-fit-cover {
  object-fit: cover;
  height: 50vh;
}
.custom-arrow {
  width: 5%;
}
.custom-arrow-icon {
  background-color: rgba(0, 0, 0, 0.6);
  padding: 20px;
  width: 40px;
  height: 40px;
  background-size: 60% 60%;
}
.feature-content {
  padding: 2rem;
}
.feature-icon {
  font-size: 3rem;
  margin-bottom: 1rem;
  display: block;
}
.feature-title {
  color: #333;
  font-weight: 700;
  margin-bottom: 1rem;
  font-size: 1.5rem;
}
.feature-description {
  color: #666;
  font-size: 1.1rem;
  line-height: 1.6;
  margin: 0;
}
.feature-image {
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.1);
  transition: transform 0.3s ease;
}
.feature-image:hover {
  transform: translateY(-5px);
}
.feature-image img {
  width: 100%;
  height: 300px;
  object-fit: cover;
}
@media (max-width: 768px) {
  .feature-content {
    padding: 1.5rem;
    text-align: center;
  }
  .feature-image img {
    height: 250px;
  }
}
</style>

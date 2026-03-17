<template>
  <div class="container py-5">
    <!-- Hero Section -->
    <div class="text-center mb-5">
      <h1 class="fw-bold text-primary display-4 mb-3">How It Works</h1>
      <p class="lead text-muted">
        Your personal guide to hassle-free parking with VPS
      </p>
    </div>

    <!-- Step-by-step Cards -->
    <div class="row g-4">
      <!-- Step 1 -->
      <div class="col-lg-4 col-md-6">
        <div class="step-card h-100">
          <div class="step-header">
            <div class="step-number">1</div>
            <h5 class="step-title">Sign Up / Log In</h5>
          </div>
          <p class="step-description">
            Create an account or sign in to start booking your parking spot. Your sessions are secured using JWT authentication.
          </p>
        </div>
      </div>

      <!-- Step 2 -->
      <div class="col-lg-4 col-md-6">
        <div class="step-card h-100">
          <div class="step-header">
            <div class="step-number">2</div>
            <h5 class="step-title">Explore Parking Lots</h5>
          </div>
          <p class="step-description">
            View live availability, price, and location of parking lots in your area—filtered and sorted for convenience.
          </p>
        </div>
      </div>

      <!-- Step 3 -->
      <div class="col-lg-4 col-md-6">
        <div class="step-card h-100">
          <div class="step-header">
            <div class="step-number">3</div>
            <h5 class="step-title">Book Instantly</h5>
          </div>
          <p class="step-description">
            Reserve your spot with one click. VPS auto-assigns the first available slot for a seamless experience.
          </p>
        </div>
      </div>

      <!-- Step 4 -->
      <div class="col-lg-4 col-md-6">
        <div class="step-card h-100">
          <div class="step-header">
            <div class="step-number">4</div>
            <h5 class="step-title">Release the Spot</h5>
          </div>
          <p class="step-description">
            Once you're done parking, release the slot. Your total time and cost are calculated and recorded automatically.
          </p>
        </div>
      </div>

      <!-- Step 5 -->
      <div class="col-lg-4 col-md-6">
        <div class="step-card h-100">
          <div class="step-header">
            <div class="step-number">5</div>
            <h5 class="step-title">Track Bookings</h5>
          </div>
          <p class="step-description">
            View your past and current bookings, parking history, and cost summary—all in one dashboard.
          </p>
        </div>
      </div>

      <!-- Step 6 -->
      <div class="col-lg-4 col-md-6">
        <div class="step-card h-100">
          <div class="step-header">
            <div class="step-number">6</div>
            <h5 class="step-title">Export & Reports</h5>
          </div>
          <p class="step-description">
            Download your booking history as CSV or receive monthly summary reports directly to your email.
          </p>
        </div>
      </div>
    </div>

    <!-- CTA -->
  <div v-if="!isLoggedIn" class="text-center mt-5">
  <router-link to="/register" class="btn btn-primary btn-lg px-5 py-3 cta-button">
    Get Started Now
  </router-link>
</div>
  </div>
</template>
<script>
export default {
  name: 'HowItWorks',
  computed: {
    isLoggedIn() {
      return !!localStorage.getItem('username'); // returns true if logged in
    }
  }
};
</script>

<style scoped>
.step-card {
  background: white;
  border: 1px solid #e9ecef;
  border-radius: 12px;
  padding: 2rem;
  transition: all 0.3s ease;
  box-shadow: 0 2px 10px rgba(0,0,0,0.05);
}

.step-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 8px 25px rgba(0,0,0,0.1);
  border-color: #007bff;
}

.step-header {
  display: flex;
  align-items: center;
  margin-bottom: 1rem;
}

.step-number {
  background: linear-gradient(135deg, #007bff, #0056b3);
  color: white;
  width: 50px;
  height: 50px;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  font-weight: bold;
  margin-right: 1rem;
  flex-shrink: 0;
}

.step-title {
  color: #333;
  margin: 0;
  font-weight: 600;
}

.step-description {
  color: #6c757d;
  line-height: 1.6;
  margin: 0;
}

.cta-button {
  background: linear-gradient(135deg, #007bff, #0056b3);
  border: none;
  border-radius: 50px;
  font-weight: 600;
  transition: all 0.3s ease;
  text-decoration: none;
}

.cta-button:hover {
  background: linear-gradient(135deg, #0056b3, #004085);
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(0,123,255,0.3);
}

.display-4 {
  background: linear-gradient(135deg, #007bff, #0056b3);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

@media (max-width: 768px) {
  .step-card {
    padding: 1.5rem;
  }
  
  .step-number {
    width: 40px;
    height: 40px;
    font-size: 1rem;
  }
}
</style>
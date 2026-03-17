<template>
  <div class="container my-5 text-center">
    <!-- Intro -->
    <h2 class="fw-bold text-primary fs-1 mb-7">Meet the Creator Behind VPS</h2>
    <p class="lead text-muted mb-5">
      VPS isn't just a project — it's a smart parking solution built with precision, passion, and modern technology. Built for real-world use, with real-world speed.
    </p>

    <!-- Team Cards -->
    <div class="row justify-content-center mb-5">
      <div class="col-md-4">
        <div class="card border-0 shadow-sm p-3 rounded-4 team-card">
<div class="text-center py-4">
  <div class="bg-primary text-white rounded-circle d-inline-flex align-items-center justify-content-center" style="width: 80px; height: 80px; font-size: 32px;">
    AN
  </div>
</div>

          <div class="card-body">
            <h5 class="card-title mb-0 fw-bold">Aditya Narthi</h5>
            <p class="text-primary fw-semibold">Full Stack Developer</p>
            <p class="small text-secondary">Passionate about electronics and software integration, Aditya built this app with Vue, Flask, and a clear goal: no more parking chaos.</p>
          </div>
        </div>
      </div>
    </div>

    <!-- Stats -->
<div class="row text-center mb-5">
  <div class="col-md-4">
    <div class="card border-0 shadow-sm rounded-4 py-4">
      <div class="card-body">
        <i class="fas fa-sync-alt fa-2x text-primary mb-3"></i>
        <h3 class="text-primary fw-bold">100%</h3>
        <p class="text-muted mb-0">Real-time Updates</p>
      </div>
    </div>
  </div>
  <div class="col-md-4">
    <div class="card border-0 shadow-sm rounded-4 py-4">
      <div class="card-body">
        <i class="fas fa-clock fa-2x text-success mb-3"></i>
        <h3 class="text-success fw-bold">24/7</h3>
        <p class="text-muted mb-0">System Availability</p>
      </div>
    </div>
  </div>
  <div class="col-md-4">
    <div class="card border-0 shadow-sm rounded-4 py-4">
      <div class="card-body">
        <i class="fas fa-lock fa-2x text-warning mb-3"></i>
        <h3 class="text-warning fw-bold">JWT</h3>
        <p class="text-muted mb-0">Secure Authentication</p>
      </div>
    </div>
  </div>
</div>

    <!-- Contact Section -->
    <div class="my-5">
  <div class="card border-0 shadow-sm rounded-4 p-4 p-md-5 bg-white">
    <div class="text-center">
      <div class="mb-3">
        <i class="fas fa-envelope-open-text fa-2x text-primary"></i>
      </div>
      <h4 class="fw-bold text-primary mb-2">Get in Touch</h4>
      <p class="text-muted mb-4">
        Have suggestions, questions, or found a bug? Drop us a line — we’d love to hear from you.
      </p>
      <button
        class="btn btn-primary btn-lg px-4 shadow-sm"
        @click.prevent="sendEmail"
      >
        <i class="fas fa-paper-plane me-2"></i>Send Email
      </button>
    </div>
  </div>
</div>
  </div>
</template>

<script>
import DefaultLayout from '@/layouts/DefaultLayout.vue';

export default {
  name: 'AboutUs',
  components: {
    DefaultLayout
  }
};
</script>

<style scoped>
.card-body i {
  display: block;
}

.card-img-top {
  height: 220px;
  object-fit: cover;
}

.team-card:hover {
  transform: translateY(-5px);
  transition: all 0.3s ease;
}
</style>
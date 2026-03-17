<template>
  <div class="d-flex flex-column min-vh-100">
    <!-- Navbar -->
    <nav class="navbar navbar-expand-lg fixed-top bg-light shadow-sm px-3 py-3">
      <div class="container-fluid d-flex justify-content-between align-items-center">

        <!-- Left: VPS -->
        <a class="navbar-brand fw-bold text-success fs-2" :href="`/user/${username}`">VPS</a>

        <!-- Toggle button for smaller screens -->
        <button
          class="navbar-toggler"
          type="button"
          data-bs-toggle="collapse"
          data-bs-target="#userNavbar"
        >
          <span class="navbar-toggler-icon"></span>
        </button>

        <!-- Center: User Links -->
        <div class="collapse navbar-collapse justify-content-center" id="userNavbar">
          <ul class="navbar-nav mb-2 mb-lg-0 ms-5">
            <li class="nav-item mx-3 fs-5">
              <router-link :to="`/user/${username}`" class="nav-link" exact-active-class="active-link" exact>Dashboard</router-link>
            </li>
            <li class="nav-item mx-3 fs-5">
              <router-link :to="`/user/${username}/lots`" class="nav-link" active-class="active-link">View Lots</router-link>
            </li>
            <li class="nav-item mx-3 fs-5">
              <router-link :to="`/user/${username}/how-it-works`" class="nav-link" active-class="active-link">Features</router-link>
            </li>
            <li class="nav-item mx-3 fs-5">
              <router-link :to="`/user/${username}/about`" class="nav-link" active-class="active-link">About Us</router-link>
            </li>
          </ul>
        </div>

<div class="dropdown">
  <button
    class="btn btn-outline-success d-flex align-items-center gap-2 px-3 py-1 rounded-pill"
    type="button"
    id="accountDropdown"
    data-bs-toggle="dropdown"
    aria-expanded="false"
  >
    <!-- 👤 Person Icon -->
    <i class="bi bi-person-circle fs-5"></i>

    <!-- Full username -->
    <span class="fw-semibold">Hello, {{ username }}</span>

    <!-- Down caret -->
    <i class="bi bi-caret-down-fill"></i>
  </button>

  <ul class="dropdown-menu dropdown-menu-end mt-2" aria-labelledby="accountDropdown">
  
    <li><a class="dropdown-item" href="#">Settings</a></li>
    <li><router-link class="dropdown-item" :to="`/user/${username}/bookings`">My Bookings</router-link></li>
    <li><hr class="dropdown-divider"></li>
    <li><button class="dropdown-item text-danger" @click="logout">Logout</button></li>
  </ul>
</div>




      </div>
    </nav>

    <!-- Main content -->
    <main class="flex-fill mt-5 pt-5">
      <router-view />
    </main>

    <!-- Footer -->
    <footer class="bg-light text-center text-lg-start mt-auto py-3 shadow-sm">
      <div class="container text-center">
        <span class="text-muted">© 2025 VPS Parking System. All rights reserved.</span>
      </div>
    </footer>
  </div>
</template>

<script>
export default {
  name: 'UserLayout',
  computed: {
    username() {
      return this.$route.params.username;
    }
  },
  methods: {
    logout() {
      localStorage.removeItem('jwt_token');
      localStorage.removeItem('username');
      localStorage.removeItem('is_admin');
      this.$router.push('/');
    }
  }
};
</script>

<style scoped>
.navbar-nav {
  display: flex;
  justify-content: center;
  align-items: center;
}

.nav-link {
  text-decoration: none;
  color: inherit;
  position: relative;
  padding-bottom: 5px;
  transition: color 0.3s ease;
}

.nav-link::after {
  content: '';
  position: absolute;
  left: 0;
  bottom: 0;
  height: 2px;
  width: 100%;
  background-color: #28a745;
  transform: scaleX(0);
  transform-origin: left;
  transition: transform 0.3s ease;
}

.nav-link.active-link::after {
  transform: scaleX(1);
}
</style>

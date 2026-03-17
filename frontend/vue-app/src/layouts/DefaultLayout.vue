<template>
  <div class="d-flex flex-column min-vh-100">
    <!-- Navbar -->
    <nav class="navbar navbar-expand-lg fixed-top bg-light shadow-sm px-3 py-3">
      <div class="container-fluid d-flex justify-content-between align-items-center">

        <!-- Left: VPS -->
        <a class="navbar-brand fw-bold text-success fs-2" href="/">VPS</a>

        <!-- Center: Nav Links -->
        <div class="collapse navbar-collapse justify-content-center" id="navbarContent">
          <ul class="navbar-nav mb-2 mb-lg-0 ms-5">
            <li class="nav-item mx-3 fs-5">
              <router-link to="/" class="nav-link" exact-active-class="active-link" exact>Home</router-link>
            </li>
            <li class="nav-item mx-3 fs-5">
              <router-link to="/lots" class="nav-link" exact-active-class="active-link">View Lots</router-link>
            </li>
            <li class="nav-item mx-3 fs-5">
              <router-link to="/how-it-works" class="nav-link" exact-active-class="active-link">Features</router-link>
            </li>
            <li class="nav-item mx-3 fs-5">
              <router-link to="/about" class="nav-link" exact-active-class="active-link">About Us</router-link>
            </li>
          </ul>
        </div>

        <!-- Right: Auth Buttons -->
        <div class="d-flex">
          <router-link to="/login" class="btn btn-success me-2">Login</router-link>
          <router-link to="/register" class="btn btn-outline-success">Register</router-link>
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

<style >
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



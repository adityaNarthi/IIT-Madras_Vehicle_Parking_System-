<template>
  <div class="container-fluid  bg-light min-vh-100">
    <!-- Header -->
    <div class="row mb-5">
      <div class="col-12">
        <div class="text-center bg-white rounded-4 shadow-sm p-5 mb-4">
          <div class="header-icon mb-3">
            <i class="fas fa-car"></i>
          </div>
          <h1 class="fw-bold text-primary display-5 mb-3">Find Your Perfect Parking Spot</h1>
          <p class="lead text-muted mb-0">
            Explore available lots near you and book instantly — stress-free parking starts here.
          </p>
        </div>
      </div>
    </div>

    <!-- Search Bar -->
    <div class="row mb-4">
      <div class="col-lg-8 col-md-10 mx-auto">
        <div class="search-container position-relative">
          <div class="search-icon">
            <i class="fas fa-search text-muted"></i>
          </div>
          <input
            v-model="searchQuery"
            class="form-control search-input shadow-sm"
            placeholder="Search by location, pin code, or name"
          />
        </div>
      </div>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="text-center py-5">
      <div class="spinner-container">
        <div class="spinner-border text-primary" role="status" style="width: 3rem; height: 3rem;">
          <span class="visually-hidden">Loading...</span>
        </div>
        <p class="text-muted mt-3">Finding parking spots for you...</p>
      </div>
    </div>

    <!-- No Data -->
    <div v-else-if="filteredLots.length === 0" class="text-center py-5">
      <div class="no-data-container">
        <div class="no-data-icon mb-3">
          <i class="fas fa-search text-muted"></i>
        </div>
        <h5 class="text-muted">No matching parking lots found</h5>
        <p class="text-muted">Try adjusting your search criteria</p>
      </div>
    </div>

    <!-- Lots List -->
    <div v-else>
      <div class="container-fluid">
        <div class="row row-cols-1 row-cols-md-2 row-cols-xl-3 g-4">
          <div v-for="lot in filteredLots" :key="lot.id" class="col">
            <div class="card parking-card h-100 border-0 shadow-sm">
              <div class="card-header bg-transparent border-0 p-4 pb-0">
                <div class="d-flex justify-content-between align-items-start">
                  <div class="lot-icon">
                    <i class="fas fa-parking text-primary"></i>
                  </div>
                  <div class="price-badge">
                    <span class="badge bg-primary px-3 py-2 rounded-pill fw-semibold fs-5">
                      ₹{{ lot.price }}/hr
                    </span>
                  </div>
                </div>
              </div>
              <div class="card-body p-4">
                <h5 class="card-title fw-bold text-dark mb-3">
                  {{ lot.name }}
                </h5>
                <div class="lot-details mb-4">
                  <div class="detail-item mb-2">
                    <i class="fas fa-map-marker-alt text-danger me-2"></i>
                    <span class="text-muted">{{ lot.address }}</span>
                  </div>
                  <div class="detail-item mb-2">
                    <i class="fas fa-map-pin text-info me-2"></i>
                    <span class="text-muted">Pin Code: {{ lot.pin_code }}</span>
                  </div>
                  <div class="detail-item mb-2">
                    <i class="fas fa-car-side text-warning me-2"></i>
                    <span class="text-muted">{{ lot.slots }} Total Slots</span>
                  </div>
                </div>
                <div class="d-flex gap-2">
                  <router-link 
                    :to="`/lots/${lot.id}`" 
                    class="btn btn-outline-success btn-sm flex-fill fw-semibold rounded-3"
                  >
                    <i class="fas fa-info-circle me-1"></i>
                    View Details
                  </router-link>
                  <router-link 
                    :to="getBookLink(lot.id)" 
                    class="btn btn-primary btn-sm flex-fill fw-semibold rounded-3"
                  >
                    <i class="fas fa-calendar-plus me-1"></i>
                    Book Now
                  </router-link>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Results Summary -->
    <div v-if="!loading && filteredLots.length > 0" class="row mt-5">
      <div class="col-12">
        <div class="text-center">
          <div class="results-summary bg-white rounded-4 shadow-sm p-4 d-inline-block">
            <span class="text-muted">
              Showing <strong class="text-success">{{ filteredLots.length }}</strong> 
              parking lot{{ filteredLots.length !== 1 ? 's' : '' }}
              <span v-if="searchQuery"> matching "<strong>{{ searchQuery }}</strong>"</span>
            </span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>


<script>
import axios from 'axios';
import DefaultLayout from '@/layouts/DefaultLayout.vue';

export default {
  name: 'ViewLots',
  components: { DefaultLayout },
  data() {
    return {
      loading: true,
      lots: [],
      searchQuery: ''
    };
  },
  computed: {
    filteredLots() {
      const query = this.searchQuery.trim().toLowerCase();
      return this.lots.filter(lot =>
        lot.name.toLowerCase().includes(query) ||
        lot.address.toLowerCase().includes(query) ||
        String(lot.pin_code).includes(query)
      );
    }
  },
  methods: {
    getBookLink(lotId) {
      const username = localStorage.getItem('username');
      return username ? `/user/${username}/book/${lotId}` : `/book/${lotId}`;
    },
    async fetchLots() {
      try {
        const response = await axios.get('http://localhost:5000/user/api/lots');
        this.lots = response.data.lots || [];
      } catch (error) {
        console.error('Error fetching lots:', error);
        alert('Failed to load parking lots.');
      } finally {
        this.loading = false;
      }
    }
  },
  mounted() {
    this.fetchLots();
  }
};
</script>

<style scoped>
.bg-light {
  background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%) !important;
}

.header-icon {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  background:linear-gradient(135deg, #0d6efd 0%, #0a58ca 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto;
  font-size: 2rem;
  color: white;
  box-shadow: 0 10px 30px rgba(60, 100, 187, 0.3);
}

.search-container {
  position: relative;
}

.search-icon {
  position: absolute;
  left: 20px;
  top: 50%;
  transform: translateY(-50%);
  z-index: 10;
  font-size: 1.1rem;
}

.search-input {
  padding: 1rem 1rem 1rem 3.5rem;
  border: 2px solid #e2e8f0;
  border-radius: 1rem;
  font-size: 1.1rem;
  transition: all 0.3s ease;
  background: white;
}

.search-input:focus {
  border-color: #4082de;
  box-shadow: 0 10px 30px rgba(60, 100, 187, 0.3);
}

.spinner-container, .no-data-container {
  padding: 3rem 1rem;
}

.no-data-icon {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  background: #f8fafc;
  display: flex;
  align-items: center;
  justify-content: center;
  margin: 0 auto;
  font-size: 1.5rem;
}

.parking-card {
  overflow: hidden;
  position: relative;
}

.parking-card::before {
  content: '';
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: linear-gradient(135deg, #0d6efd 0%, #0a58ca 100%);
}

.lot-icon {
  width: 45px;
  height: 45px;
  border-radius: 12px;
  background: rgba(16, 185, 129, 0.1);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
}

.detail-item {
  display: flex;
  align-items: center;
  font-size: 0.95rem;
}

.detail-item i {
  width: 20px;
  text-align: center;
}

.btn-outline-success:hover {
  background: #10b981;
  border-color: #10b981;
}

.btn-success {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  border-color: #10b981;
}

.btn-success:hover {
  background: linear-gradient(135deg, #059669 0%, #047857 100%);
  border-color: #059669;
}

.results-summary {
  border: 1px solid #e2e8f0;
  font-size: 0.95rem;
}

@media (max-width: 768px) {
  .header-icon {
    width: 60px;
    height: 60px;
    font-size: 1.5rem;
  }

  .display-5 {
    font-size: 2rem !important;
  }

  .search-input {
    padding: 0.8rem 0.8rem 0.8rem 3rem;
    font-size: 1rem;
  }

  .card-body {
    padding: 1.5rem !important;
  }
}

</style>
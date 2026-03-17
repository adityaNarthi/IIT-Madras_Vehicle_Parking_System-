<template>
  <div class="container-fluid bg-light min-vh-100">
    
    <!-- Search and Add Button -->
    <div class="row mb-4 py-5">
      <div class="col-lg-8 col-md-10 mx-auto">
        <div class="d-flex gap-3 align-items-center">
          <div class="search-container position-relative flex-grow-1">
            <div class="search-icon">
              <i class="fas fa-search text-muted"></i>
            </div>
            <input
              v-model="searchQuery"
              class="form-control search-input shadow-sm"
              placeholder="Search by name or pincode..."
            />
          </div>
          <router-link to="/admin/lots/create" class="btn btn-success btn-lg rounded-3 px-4 shadow-sm">
            <i class="fas fa-plus-circle me-2"></i> Add New Lot
          </router-link>
        </div>
      </div>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="text-center py-5">
      <div class="spinner-container">
        <div class="spinner-border text-primary" role="status" style="width: 3rem; height: 3rem;">
          <span class="visually-hidden">Loading...</span>
        </div>
        <p class="text-muted mt-3">Loading parking lots...</p>
      </div>
    </div>

    <!-- No Data -->
    <div v-else-if="filteredLots.length === 0" class="text-center py-5">
      <div class="no-data-container">
        <div class="no-data-icon mb-3">
          <i class="fas fa-search text-muted"></i>
        </div>
        <h5 class="text-muted">No parking lots found</h5>
        <p class="text-muted">Try adjusting your search criteria or add a new lot</p>
      </div>
    </div>

    <!-- Lots Grid -->
    <div v-else>
      <div class="container-fluid">
        <div class="row row-cols-1 row-cols-md-2 row-cols-xl-3 g-4">
          <div v-for="lot in filteredLots" :key="lot.id" class="col">
            <div class="card parking-card h-100 border-0 shadow-sm">
              <div class="card-header bg-transparent border-0 p-4 pb-0">
                <div class="d-flex justify-content-between align-items-start">
                  <div class="lot-icon">
                    <i class="fas fa-building text-primary"></i>
                  </div>
   
                </div>
              </div>
              <div class="card-body p-4">
                <h5 class="card-title fw-bold text-dark mb-3">{{ lot.name }}</h5>
                <div class="lot-details mb-4">
                  <div class="detail-item mb-2">
                    <i class="fas fa-map-marker-alt text-danger me-2"></i>
                    <span class="text-muted">{{ lot.location }}</span>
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
                  <div class="d-flex gap-2 mb-2">
                    <router-link 
                      :to="`/admin/lots/view/${lot.id}`" 
                      class="btn btn-outline-success btn-sm flex-fill fw-semibold rounded-3"
                    >
                      <i class="fas fa-eye me-1"></i>
                      View
                    </router-link>

                    <router-link 
                      v-if="lot.status !== 'X'"
                      :to="`/admin/lots/edit/${lot.id}`" 
                      class="btn btn-outline-primary btn-sm flex-fill fw-semibold rounded-3"
                    >
                      <i class="fas fa-edit me-1"></i>
                      Edit
                    </router-link>
                  </div>

                  <button 
                    v-if="lot.status !== 'X'"
                    @click="deleteLot(lot.id)" 
                    class="btn btn-outline-danger btn-sm w-100 fw-semibold rounded-3"
                  >
                    <i class="fas fa-trash me-1"></i>
                    Delete Lot
                  </button>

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
              Managing <strong class="text-primary">{{ filteredLots.length }}</strong> 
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

export default {
  name: 'ManageLots',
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
        String(lot.pin_code).includes(query)
      );
    }
  },
  methods: {
    async fetchLots() {
      try {
        const response = await axios.get('http://localhost:5000/admin/api/lots');
        this.lots = response.data.lots || [];
      } catch (error) {
        console.error('Failed to fetch lots:', error);
        alert('Failed to load parking lots.');
      } finally {
        this.loading = false;
      }
    },
    async deleteLot(id) {
      if (confirm('Are you sure you want to delete this lot and all its parking spots?')) {
        try {
          await axios.delete(`http://localhost:5000/admin/api/lots/${id}`);
          await this.fetchLots();
          alert('Parking lot deleted successfully!');
        } catch (error) {
          console.error('Failed to delete lot:', error);
          alert('Error deleting parking lot.');
        }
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
  background: linear-gradient(135deg, #0d6efd 0%, #0a58ca 100%);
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

.btn-success {
  background: linear-gradient(135deg, #10b981 0%, #059669 100%);
  border-color: #10b981;
  transition: all 0.3s ease;
}

.btn-success:hover {
  background: linear-gradient(135deg, #059669 0%, #047857 100%);
  border-color: #059669;
  transform: translateY(-2px);
  box-shadow: 0 8px 25px rgba(16, 185, 129, 0.3);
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
  transition: all 0.3s ease;
}

.parking-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 15px 40px rgba(0, 0, 0, 0.1) !important;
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
  background: rgba(13, 110, 253, 0.1);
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

.btn-outline-primary:hover {
  background: #0d6efd;
  border-color: #0d6efd;
  transform: translateY(-1px);
}

.btn-outline-success:hover {
  background: #10b981;
  border-color: #10b981;
  transform: translateY(-1px);
}

.btn-outline-danger:hover {
  background: #ef4444;
  border-color: #ef4444;
  transform: translateY(-1px);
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

  .d-flex.gap-3 {
    flex-direction: column;
    gap: 1rem !important;
  }
}
</style>
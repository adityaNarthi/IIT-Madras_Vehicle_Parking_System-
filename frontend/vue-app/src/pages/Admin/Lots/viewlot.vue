<template>
  <div class="container mt-5">
    <h2 class="fw-bold mb-4 text-primary">Parking Lot Details</h2>

    <div v-if="lot" class="card shadow p-4 border-0 rounded-4">
      <h4 class="mb-4 text-primary fw-semibold">{{ lot.name }}</h4>

      <!-- Info section -->
      <div class="row gy-4">
        <div class="col-md-6">
          <div class="d-flex align-items-start">
            <i class="bi bi-geo-alt text-primary fs-5 me-2"></i>
            <div>
              <p class="mb-1 text-muted fw-bold">Address</p>
              <p class="mb-0">{{ lot.address }}</p>
            </div>
          </div>
        </div>

        <div class="col-md-6">
          <div class="d-flex align-items-start">
            <i class="bi bi-pin-map text-primary fs-5 me-2"></i>
            <div>
              <p class="mb-1 text-muted fw-bold">Pin Code</p>
              <p class="mb-0">{{ lot.pin_code }}</p>
            </div>
          </div>
        </div>

        <div class="col-md-6">
          <div class="d-flex align-items-start">
            <i class="bi bi-grid-3x3 text-primary fs-5 me-2"></i>
            <div>
              <p class="mb-1 text-muted fw-bold">Total Slots</p>
              <p class="mb-0">{{ lot.number_of_spots }}</p>
            </div>
          </div>
        </div>

        <div class="col-md-6">
          <div class="d-flex align-items-start">
            <i class="bi bi-currency-rupee text-primary fs-5 me-2"></i>
            <div>
              <p class="mb-1 text-muted fw-bold">Price per Hour</p>
              <p class="mb-0">₹{{ lot.price_per_hour }}</p>
            </div>
          </div>
        </div>

<div class="col-md-6">
  <div class="d-flex align-items-start">
    <i
      class="bi bi-circle-fill fs-6 me-2"
      :class="lot.status !== 'X' ? 'text-success' : 'text-secondary'"
    ></i>
    <div>
      <p class="mb-1 text-muted fw-semibold">Status</p>
      <span
        :class="lot.status !== 'X' ? 'badge bg-success' : 'badge bg-secondary'"
      >
        {{ lot.status !== 'X' ? 'Active' : 'Inactive' }}
      </span>
    </div>
  </div>
</div>

      </div>

      <!-- Parking Layout -->
      <div class="mt-5">
        <h5 class="mb-3 fw-bold text-primary">Parking Layout</h5>
        <div class="parking-grid">
          <div
            v-for="(slot, index) in lot.slots.filter(s => s.status !== 'X')"
            :key="slot.id"
            class="parking-slot"
            :class="slot.status === 'O' ? 'occupied' : 'available'"
          >
            <div class="d-flex flex-column align-items-center w-100">
              <span class="mb-2">Slot {{ index + 1 }}</span>
              <div v-if="isAdmin">
                <button
                  class="btn btn-sm w-100 mt-auto btn-outline-secondary rounded-pill"
                  @click="viewSlot(slot.id)"
                >
                  View
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Actions -->
      <div v-if="isAdmin && lot.status!='X' " class="mt-4">
        <router-link
          :to="`/admin/lots/edit/${lot.id}`"
          class="btn btn-outline-primary me-2"
        >
          <i class="bi bi-pencil-square me-1"></i> Edit
        </router-link>
        <button @click="deleteLot" class="btn btn-outline-danger">
          <i class="bi bi-trash me-1"></i> Delete
        </button>
      </div>
    </div>

    <div v-else class="text-center py-5">
      <div class="spinner-border text-primary" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
      <p class="text-muted mt-3">Loading parking lot details...</p>
    </div>
  </div>
</template>


<script>
import axios from 'axios';

export default {
  name: 'ViewLot',
  data() {
    return {
      lot: null
    };
  },
  computed: {
    isAdmin() {
      return localStorage.getItem('is_admin') === 'true';
    }
  },
  methods: {
    async fetchLot() {
      const lotId = this.$route.params.id;
      try {
        const response = await axios.get(`http://localhost:5000/admin/api/lots/${lotId}`);
        this.lot = response.data.lot;
      } catch (error) {
        console.error('Error fetching lot:', error);
        alert('Failed to load lot details.');
      }
    },
    async deleteLot() {
      if (confirm('Are you sure you want to delete this lot?')) {
        try {
          await axios.delete(`http://localhost:5000/admin/api/lots/${this.lot.id}`);
          alert('Lot deleted successfully!');
          this.$router.push('/admin/lots');
        } catch (error) {
          console.error('Error deleting lot:', error);
          alert('Failed to delete lot.');
        }
      }
    },
    viewSlot(slotId) {
      this.$router.push(`/admin/slots/view/${slotId}`);
    }
  },
  mounted() {
    this.fetchLot();
  }
};
</script>

<style scoped>
.card {
  border-radius: 12px;
}

.badge {
  font-size: 0.95rem;
  padding: 0.4em 0.7em;
}

/* Parking Grid Styling */
.parking-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(100px, 1fr));
  gap: 16px;
  border: 2px dashed #ccc;
  padding: 20px;
  background: #f8f9fa;
  border-radius: 10px;
}

.parking-slot {
  background-color: #e9ecef;
  border: 3px solid #adb5bd;
  border-radius: 8px;
  height: 100px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  font-weight: 600;
  cursor: default;
  transition: 0.3s ease;
  padding: 5px;
}

.parking-slot.available {
  background-color: #d4edda;
  border-color: #28a745;
  color: #155724;
}

.parking-slot.occupied {
  background-color: #f8d7da;
  border-color: #dc3545;
  color: #721c24;
}

.parking-slot:hover {
  transform: scale(1.03);
  opacity: 0.95;
}

.btn-outline-secondary {
  font-size: 0.8rem;
}
</style>

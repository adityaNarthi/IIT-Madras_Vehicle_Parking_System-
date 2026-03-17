<template>
  <div class="container mt-5">
    <h2 class="fw-bold mb-4">Slot Details</h2>

    <div v-if="slot" class="card p-4 shadow">
      <p><strong>Slot ID:</strong> {{ slot.spot_id }}</p>
      <p>
        <strong>Status:</strong>
        <span :class="slot.status === 'O' ? 'badge bg-danger' : 'badge bg-success'">
          {{ slot.status === 'O' ? 'Occupied' : 'Available' }}
        </span>
      </p>

      <div v-if="slot.reservation" class="mt-4">
        <h5 class="text-primary">Reservation Details</h5>
        <p><strong>User:</strong> {{ slot.reservation.user.name }}</p>
        <p><strong>Email:</strong> {{ slot.reservation.user.email }}</p>
        <p><strong>Phone:</strong> {{ slot.reservation.user.phone }}</p>
        <p><strong>Vehicle:</strong> {{ slot.reservation.vehicle_number }}</p>
        <p><strong>Start Time:</strong> {{ formatDate(slot.reservation.parking_timestamp) }}</p>
        <p><strong>End Time:</strong> 
          {{ slot.reservation.leaving_timestamp ? formatDate(slot.reservation.leaving_timestamp) : 'Still Parked' }}
        </p>
      
      </div>

      <div v-else class="text-muted">No active or past reservation found for this slot.</div>
    </div>

    <div v-else class="text-muted">Loading slot details...</div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'ViewSlot',
  data() {
    return {
      slot: null
    };
  },
  methods: {
    async fetchSlotDetails() {
      const slotId = this.$route.params.id;
      try {
        const response = await axios.get(`http://localhost:5000/admin/api/slots/${slotId}`);
        this.slot = response.data;
      } catch (err) {
        console.error('Error fetching slot:', err);
        alert('Could not load slot details.');
      }
    },
    formatDate(datetimeStr) {
      const d = new Date(datetimeStr);
      return d.toLocaleString();
    }
  },
  mounted() {
    this.fetchSlotDetails();
  }
};
</script>

<style scoped>
.badge {
  font-size: 0.9rem;
  padding: 0.4em 0.7em;
}
</style>

<template>
  <div class="container mt-5">
    <h2 class="fw-bold mb-4">User Details</h2>
    
    <div v-if="user" class="mb-4">
      <p><strong>Name:</strong> {{ user.username }}</p>
      <p><strong>Email:</strong> {{ user.email }}</p>
      <p><strong>Phone:</strong> {{ user.phone }}</p>
      <p><strong>Role:</strong> 
        <span :class="user.is_admin ? 'badge bg-danger' : 'badge bg-primary'">
          {{ user.is_admin ? 'Admin' : 'User' }}
        </span>
      </p>
    </div>

    <h4 class="fw-bold">Bookings</h4>
    <div v-if="bookings.length === 0" class="text-muted">No bookings found.</div>
    <div class="mb-3">
      <input 
        v-model="searchQuery" 
        type="text" 
        class="form-control" 
        placeholder="Search by vehicle number, slot or status..."
      />
    </div>

    <div v-if="bookings.length === 0" class="text-muted">No bookings found.</div>
    
    
    <div class="table-responsive" v-else>
      <table class="table table-bordered table-hover mt-3">
        <thead class="table-light">
          <tr>
            <th>#</th>
            <th>Slot</th>
            <th>Lot Name</th>
            <th>Vehicle</th>
            <th>Start</th>
            <th>End</th>
            <th>Status</th>
            <th>Cost</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="(b, index) in filteredBookings" :key="b.reservation_id">

            <td>{{ index + 1 }}</td>
            <td>{{ b.spot_id }}</td>
            <td>{{ b.lot_name }}</td>
            <td>{{ b.vehicle_number }}</td>
            <td>{{ formatDate(b.start_time) }}</td>
            <td>{{ b.end_time ? formatDate(b.end_time) : 'Still Parked' }}</td>
            <td>
              <span :class="b.status === 'Active' ? 'badge bg-success' : 'badge bg-secondary'">
                {{ b.status }}
              </span>
            </td>
            <td>{{ b.cost !== null ? '₹' + b.cost : '-' }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'ViewUser',
  data() {
    return {
      user: null,
      bookings: [],
      searchQuery: ''
    };
  },
  computed: {
    filteredBookings() {
      const q = this.searchQuery.toLowerCase();
      return this.bookings.filter(b =>
        b.vehicle_number.toLowerCase().includes(q) ||
        b.status.toLowerCase().includes(q) ||
        String(b.spot_id).includes(q)
      );
    }
  },
  methods: {
    async fetchUserDetails() {
      const userId = this.$route.params.id;
      try {
        const res = await axios.get(`http://localhost:5000/admin/api/users/${userId}`);
        this.user = res.data.user;
        this.bookings = res.data.bookings;
      } catch (error) {
        console.error('Failed to load user', error);
        alert('Error loading user details.');
      }
    },
    formatDate(str) {
      return new Date(str).toLocaleString();
    }
  },
  mounted() {
    this.fetchUserDetails();
  }
};
</script>

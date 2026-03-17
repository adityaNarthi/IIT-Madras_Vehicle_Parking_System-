<template>
  <div class="container mt-5">
    <h2 class="fw-bold mb-4">All Bookings</h2>

    <div v-if="bookings.length === 0" class="text-muted">No bookings found.</div>

    <div class="table-responsive" v-else>
        <div class="mb-3">
        <input
            type="text"
            class="form-control"
            v-model="searchTerm"
            placeholder="Search by user, email, vehicle or slot..."
        />
    </div>

      <table class="table table-bordered table-hover">
        <thead class="table-light">
          <tr>
            <th>#</th>
            <th>User</th>
            <th>Email</th>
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
          <tr v-for="(booking, index) in filterBookings" :key="booking.reservation_id">
            <td>{{ index + 1 }}</td>
            <td>{{ booking.user.name }}</td>
            <td>{{ booking.user.email }}</td>
            <td>{{ booking.spot_id }}</td>
            <td>{{ booking.lot_name }}</td>
            <td>{{ booking.vehicle_number }}</td>
            <td>{{ formatDate(booking.start_time) }}</td>
            <td>
              {{ booking.end_time ? formatDate(booking.end_time) : 'Still Parked' }}
            </td>
            <td>
              <span :class="booking.status === 'Active' ? 'badge bg-success' : 'badge bg-secondary'">
                {{ booking.status }}
              </span>
            </td>
            <td>
              {{ booking.cost !== null ? '₹' + booking.cost : '-' }}
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'ViewAllBookings',
  data() {
    return {
      bookings: [],
      searchTerm:''
    };
  },
  computed:{
    filterBookings(){
        const term=this.searchTerm.toLowerCase();
        return this.bookings.filter(b => {
            return ( 
                b.user.name.toLowerCase().includes(term) ||
                b.user.email.toLowerCase().includes(term) ||
                b.vehicle_number?.toLowerCase().includes(term) ||
                b.spot_id.toString().includes(term) 
            );
        });
    },
  },
  methods: {
    async fetchBookings() {
      try {
        const res = await axios.get('http://localhost:5000/admin/api/bookings');
        this.bookings = res.data.bookings;
      } catch (error) {
        console.error('Error fetching bookings:', error);
        alert('Could not load bookings');
      }
    },
    formatDate(dateStr) {
      const d = new Date(dateStr);
      return d.toLocaleString();
    }
  },
  mounted() {
    this.fetchBookings();
  }
};
</script>

<style scoped>
.badge {
  font-size: 0.85rem;
  padding: 0.35em 0.65em;
}
</style>

<template>
  <div class="container mt-5">
    <h2>My Bookings</h2>

    <div v-if="loading" class="text-muted">Loading your bookings...</div>
    <div v-else-if="bookings.length === 0" class="text-muted">No bookings found.</div>

    <div v-else>
      <div
        v-for="booking in bookings"
        :key="booking.reservation_id"
        class="card p-3 mb-3"
      >
        <p><strong>Parking Lot:</strong> {{ booking.lot_name }}</p>
        <p><strong>Spot ID:</strong> {{ booking.spot_id }}</p>
        <p><strong>Vehicle No.:</strong> {{ booking.vehicle_number }}</p>

        <p><strong>Start:</strong> {{ formatDate(booking.parking_timestamp) }}</p>
        <p><strong>End:</strong> {{ formatDate(booking.leaving_timestamp) }}</p>
        <p><strong>Cost:</strong> ₹{{ booking.parking_cost || 0 }}</p>
        

        <button
            v-if="!booking.leaving_timestamp"
            class="btn btn-danger mt-2"
            @click="releaseBooking(booking.reservation_id)"
            >
            Release Slot
        </button>
      </div>
    </div>
  </div>
</template>

<script>
import axios from 'axios'
import { useRoute, useRouter } from 'vue-router'

export default {
  name: 'UserBookings',
  setup() {
    const route = useRoute()
    const router = useRouter()
    const username = route.params.username
    return { route, router, username }
  },
  data() {
    return {
      bookings: [],
      loading: true
    }
  },
  mounted() {
    this.fetchBookings()
  },
  methods: {
    async releaseBooking(reservationId) {
      const token = localStorage.getItem('jwt_token')
      if (!token) {
        alert('Please login again.')
        this.$router.push('/login')
        return
      }

      const baseUrl = import.meta.env.VITE_API_BASE_URL
      try {
        const response = await axios.post(
          `${baseUrl}/user/api/release/${reservationId}`,
          {},
          {
            headers: {
              Authorization: `Bearer ${token}`
            }
          }
        )

        alert(response.data.message || 'Slot released successfully')
        this.fetchBookings() // Refresh list
      } catch (error) {
        console.error('Release failed:', error)
        alert(error.response?.data?.message || 'Could not release slot')
      }
    },

    async fetchBookings() {
      const token = localStorage.getItem('jwt_token')
      if (!token) {
        alert('Please log in to view your bookings.')
        this.$router.push('/login')
        return
      }

      const baseUrl = import.meta.env.VITE_API_BASE_URL
      try {
        const response = await axios.get(
          `${baseUrl}/user/api/bookings/${this.username}`,
          {
            headers: {
              Authorization: `Bearer ${token}`
            }
          }
        )

        // Sort active bookings on top
        this.bookings = response.data.bookings.sort((a, b) => {
          if (!a.leaving_timestamp && b.leaving_timestamp) return -1
          if (a.leaving_timestamp && !b.leaving_timestamp) return 1
          return new Date(b.parking_timestamp) - new Date(a.parking_timestamp)
        })

      } catch (error) {
        console.error('Error fetching bookings:', error)
        const status = error.response?.status
        if (status === 401 || status === 422) {
          alert('Session expired or unauthorized. Please login again.')
          localStorage.removeItem('jwt_token')
          this.$router.push('/login')
        } else {
          alert(error.response?.data?.message || 'Could not fetch bookings.')
        }
      } finally {
        this.loading = false
      }
    },

    formatDate(ts) {
      return ts
        ? new Date(ts).toLocaleString('en-IN', {
            timeZone: 'Asia/Kolkata',
            hour12: true,
            year: 'numeric',
            month: 'short',
            day: 'numeric',
            hour: '2-digit',
            minute: '2-digit'
          })
        : '-'
    }
  }
}
</script>

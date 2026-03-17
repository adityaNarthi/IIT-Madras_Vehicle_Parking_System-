<template>
  <div class="container mt-5">
    <h2>Book Parking Slot</h2>

    <div v-if="lotDetails">
      <div class="card p-3 mt-3">
        <p><strong>Lot Name:</strong> {{ lotDetails.prime_location_name }}</p>
        <p><strong>Pincode:</strong> {{ lotDetails.pin_code }}</p>
        <p><strong>Price/hr:</strong> ₹{{ lotDetails.price_per_hour }}</p>
      </div>

      <div class="mt-3">
        <label class="form-label">Vehicle Number</label>
        <input v-model="vehicleNumber" class="form-control" placeholder="e.g. KA01AB1234" />
      </div>

      <button @click="bookSlot" class="btn btn-primary mt-3">Book Slot</button>
    </div>

    <div v-else>
      <p>Loading lot details...</p>
    </div>
  </div>
</template>

<script>
import axios from 'axios'
import { useRoute, useRouter } from 'vue-router'

export default {
  name: 'UserBookLot',
  setup() {
    const route = useRoute()
    const router = useRouter()
    const lotId = Number(route.params.lotid)
    const username = route.params.username

    return {
      route,
      router,
      lotId,
      username
    }
  },
  data() {
    return {
      lotDetails: null,
      vehicleNumber: ''
    }
  },
  mounted() {
    this.fetchLotDetails()
  },
  methods: {
    async fetchLotDetails() {
      const baseUrl = import.meta.env.VITE_API_BASE_URL
      try {
        const response = await axios.get(`${baseUrl}/user/api/lots/${this.lotId}`)
        this.lotDetails = response.data
      } catch (error) {
        alert('Failed to load lot details')
        console.error(error)
      }
    },
async bookSlot() {
  const vehicleNumberPattern = /^[A-Z]{2}\d{2}[A-Z]{2}\d{4}$/i
  if (!this.vehicleNumber) {
    alert('Please enter vehicle number')
    return
  }
  if (!vehicleNumberPattern.test(this.vehicleNumber)) {
    alert('Please enter valid vehicle number')
    return
  }

  const token = localStorage.getItem('jwt_token')
  if (!token) {
    alert('Please login to book')
    this.$router.push('/login')
    return
  }

  const baseUrl = import.meta.env.VITE_API_BASE_URL
  try {
    const payload = { vehicle_number: this.vehicleNumber }
    console.log('Payload:', payload)
    console.log('Token:', token)
    console.log('LotId:', this.lotId)

    const response = await axios.post(
      `${baseUrl}/user/api/book/${this.lotId}`,
      payload,
      {
        headers: {
          'Authorization': `Bearer ${token}`,
          'Content-Type': 'application/json'
        }
      }
    )
    
    alert(response.data.message)
    this.$router.push(`/user/${this.username}`)
  } catch (error) {
    console.error('Full error:', error)
    console.error('Response data:', error.response?.data)
    console.error('Response status:', error.response?.status)
    
    if (error.response?.status === 422) {
      alert('Invalid token or request format. Please login again.')
      localStorage.removeItem('jwt_token')
      this.$router.push('/login')
    } else {
      alert(error.response?.data?.message || 'Booking failed')
    }
  }
}

  }
}
</script>

<template>
  <div class="container mt-5">
    <h2 class="mb-4 fw-bold">Add New Parking Lot</h2>

    <form @submit.prevent="submitLot">
      <div class="mb-3">
        <label for="name" class="form-label">Lot Name</label>
        <input type="text" v-model="lot.prime_location_name" class="form-control" id="name" required>
      </div>

      <div class="mb-3">
        <label for="address" class="form-label">Address</label>
        <input type="text" v-model="lot.address" class="form-control" id="address" required>
      </div>

      <div class="mb-3">
        <label for="pin_code" class="form-label">Pin Code</label>
        <input type="text" v-model="lot.pin_code" class="form-control" id="pin_code" required>
      </div>

      <div class="mb-3">
        <label for="slots" class="form-label">Number of Slots</label>
        <input type="number" v-model.number="lot.number_of_spots" class="form-control" id="slots" required min="1">
      </div>

      <div class="mb-3">
        <label for="price" class="form-label">Price per Hour (₹)</label>
        <input type="number" v-model.number="lot.price_per_hour" class="form-control" id="price" required min="0">
      </div>

      <button type="submit" class="btn btn-success">Create Lot</button>
      <router-link to="/admin/lots" class="btn btn-secondary ms-2">Cancel</router-link>
    </form>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'CreateLot',
  data() {
    return {
      lot: {
        prime_location_name: '',
        address: '',
        pin_code: '',
        number_of_spots: 0,
        price_per_hour: 0
      }
    };
  },
  methods: {
    async submitLot() {
      if(!/^\d{6}$/.test(this.lot.pin_code)){
        alert('Please enter valid Pincode');
        return;
      }
      if (this.lot.number_of_spots < 1 || this.lot.number_of_spots > 50) {
      alert('Number of slots must be between 1 and 50');
      return;
    }
      try {
        await axios.post('http://localhost:5000/admin/api/lots', this.lot);
        alert('Parking lot created successfully!');
        this.$router.push('/admin/lots');
      } catch (error) {
        if(error.response && error.response.status===409){
          console.error('Name already exists', error);
          alert('Name already exists');
        }else{
        console.error('Error creating lot:', error);
        alert('Failed to create parking lot.');
        }
      }
    }
  }
};
</script>

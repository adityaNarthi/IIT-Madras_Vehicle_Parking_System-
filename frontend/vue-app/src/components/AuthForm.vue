<template>
<div
  class="d-flex justify-content-center align-items-center min-vh-100"
  style="margin-top: -100px; background: url('/images/carPark.png') no-repeat center center / cover;"
>
    <div class="card shadow p-4" style="width: 100%; max-width: 420px">
      <h3 class="text-center mb-4 fw-bold">{{ formTitle }}</h3>

      <form @submit.prevent="submitForm">
        <div class="mb-3">
          <label class="form-label">Username</label>
          <input
            v-model="formData.username"
            class="form-control"
            placeholder="Enter username"
            required
          />
        </div>

        <div class="mb-3">
          <label class="form-label">Password</label>
          <input
            v-model="formData.password"
            type="password"
            class="form-control"
            placeholder="Enter password"
            required
            minlength="1"
          />
        </div>

        <!-- Register-specific fields -->
        <div v-if="mode === 'register'" class="mb-3">
          <label class="form-label">Email</label>
          <input
            v-model="formData.email"
            type="email"
            class="form-control"
            placeholder="Enter email"
            required
          />
        </div>

        <div v-if="mode === 'register'" class="mb-3">
          <label class="form-label">Phone Number</label>
          <input
            v-model="formData.phone_num"
            type="tel"
            class="form-control"
            placeholder="Enter phone number"
            required
            pattern="[0-9]{10}"

            title="Phone number must be exactly 10 digits"
          />
        </div>

        <button type="submit" class="btn btn-primary w-100">
          {{ buttonLabel }}
        </button>
      </form>
    </div>
  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'AuthForm',
  props: ['mode'], // 'login' or 'register'
  data() {
    return {
      formData: {
        username: '',
        password: '',
        email: '',
        phone_num: ''
      }
    }
  },
  computed: {
    formTitle() {
      return this.mode === 'register' ? 'Create Account' : 'Welcome Back'
    },
    buttonLabel() {
      return this.mode === 'register' ? 'Register' : 'Login'
    }
  },
  methods: {
    async submitForm() {
      const endpoint = this.mode === 'register' ? '/api/register' : '/api/login'
      const baseUrl = import.meta.env.VITE_API_BASE_URL

      try {
        const response = await axios.post(`${baseUrl}${endpoint}`, this.formData, {
          withCredentials: true
        })

        alert(response.data.message)

        if (this.mode === 'login') {
          const token = response.data.token || response.data.access_token
          if (!token) throw new Error('No token received from server')

          const isAdmin = response.data.is_admin === true || response.data.is_admin === 'true' || response.data.is_admin === 1 || response.data.is_admin === '1'

          localStorage.setItem('jwt_token', token)
          localStorage.setItem('username', this.formData.username)
          localStorage.setItem('is_admin', isAdmin ? 'true' : 'false')

          if (this.$router) {
            this.$router.push(isAdmin ? '/admin' : `/user/${this.formData.username}`)
          } else {
            alert('Router not available')
          }
        }
      } catch (error) {
        console.error('Auth failed:', error)
        alert(error.response?.data?.message || 'Request failed')
      }
    }
  }
}
</script>

<style scoped>
body {
  background-color: #f8f9fa;
}

.card {
  border-radius: 12px;
}

input::placeholder {
  font-size: 0.9rem;
  color: #6c757d;
}

button {
  font-weight: 500;
}
</style>

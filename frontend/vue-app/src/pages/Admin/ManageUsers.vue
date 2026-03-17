<template>
  <div class="container mt-5 pt-4">
    <h2 class="mb-4">Manage Users</h2>


    <!-- Search Input -->
    <div class="mb-3">
      <input
        type="text"
        v-model="searchQuery"
        class="form-control"
        placeholder="Search by username, email, or phone"
      />
    </div>

    <!-- Users Table -->
    <div class="table-responsive">
      <table class="table table-striped table-hover">
        <thead class="table-success">
          <tr>
            <th>ID</th>
            <th>Username</th>
            <th>Email</th>
            <th>Phone</th>
            <th>Role</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in filteredUsers" :key="user.user_id">
            <td>{{ user.user_id }}</td>
            <td>{{ user.username }}</td>
            <td>{{ user.email }}</td>
            <td>{{ user.phone_num }}</td>
            <td>
              <span class="badge" :class="user.is_admin ? 'bg-danger' : 'bg-primary'">
                {{ user.is_admin ? 'Admin' : 'User' }}
              </span>
            </td>
            <td>
             <div v-if="!user.is_admin">
              <router-link :to="`/admin/users/view/${user.user_id}`" class="btn btn-sm btn-outline-success me-2">
                <i class="bi bi-eye"></i>
              </router-link>
        
              </div>
            </td>
          </tr>
          <tr v-if="filteredUsers.length === 0">
            <td colspan="6" class="text-center text-muted">No users found.</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'ManageUsers',
  data() {
    return {
      users: [],
      searchQuery: ''
    };
  },
  mounted() {
    this.fetchUsers();
  },
  methods: {
    async fetchUsers() {
      try {
        const response = await axios.get('http://localhost:5000/admin/api/users', {
          withCredentials: true
        });
        this.users = response.data;
      } catch (err) {
        console.error('Error fetching users:', err);
      }
    },
    async deleteUser(userId) {
      if (confirm('Are you sure you want to delete this user?')) {
        try {
          await axios.delete(`http://localhost:5000/admin/api/users/${userId}`);
          this.users = this.users.filter(user => user.user_id !== userId);
        } catch (err) {
          console.error('Error deleting user:', err);
        }
      }
    }
  },
  computed: {
    filteredUsers() {
      const query = this.searchQuery.trim().toLowerCase();
      if (!query) return this.users;

      return this.users.filter(user =>
        user.username.toLowerCase().includes(query) ||
        user.email.toLowerCase().includes(query) ||
        user.phone_num.toLowerCase().includes(query)
      );
    }
  }
};
</script>

<style scoped>
h2 {
  font-weight: 600;
}
</style>

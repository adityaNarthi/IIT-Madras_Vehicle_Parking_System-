<script>
import axios from 'axios';

export default {
  name: 'BookLot',
  data() {
    return {
      lot: null,
      error: null
    };
  },
  async mounted() {
    try {
      const lotId = this.$route.params.id;
      const response = await axios.get(`http://localhost:5000/user/api/bookinfo/${lotId}`, {
        headers: {
          Authorization: `Bearer ${localStorage.getItem('token')}`
        }
      });
      this.lot = response.data.lot;
    } catch (err) {
      if (err.response && err.response.status === 401) {
        this.error = 'Please login to book';
        this.$router.push('/login');
      } else {
        this.error = 'Failed to load booking info';
      }
    }
  }
};
</script>

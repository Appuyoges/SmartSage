<template>
  <div class="job-listings">
    <h1 class="heading">🌟 Job Openings - Google India 🌟</h1>

    <div class="filters">
      <select v-model="selectedLocation" @change="fetchJobs" class="location-select">
        <option v-for="loc in locations" :key="loc" :value="loc">{{ loc }}</option>
      </select>
    </div>

    <div v-if="loading" class="loading">
      Loading job openings...
    </div>

    <div v-else-if="error" class="error">
      {{ error }}
    </div>

    <div v-else class="jobs-grid">
      <div v-for="(job, index) in jobs" :key="index" class="job-card">
        <h2>{{ job.title }}</h2>
        <p>{{ job.location }}</p>
        <a :href="job.link" target="_blank" class="apply-btn">Apply Now</a>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: "JobListings",
  data() {
    return {
      jobs: [],
      loading: true,
      error: null,
      selectedLocation: "Chennai, Tamil Nadu, India",
      locations: [
        "Chennai, Tamil Nadu, India",
        "Hyderabad, Telangana, India",
        "Bengaluru, Karnataka, India",
        "Gurugram, Haryana, India",
        "Mumbai, Maharashtra, India"
      ]
    };
  },
  mounted() {
    this.fetchJobs();
  },
  methods: {
    async fetchJobs() {
      this.loading = true;
      this.error = null;
      try {
        const response = await fetch(`http://127.0.0.1:8000/google-jobs?location=${encodeURIComponent(this.selectedLocation)}`);
        if (!response.ok) {
          throw new Error(`Failed to fetch job openings. Status: ${response.status}`);
        }
        const data = await response.json();
        this.jobs = data;
      } catch (err) {
        this.error = err.message;
      } finally {
        this.loading = false;
      }
    }
  }
};
</script>

<style scoped>
.job-listings {
  padding: 20px;
  background-color: #f5f7fa;
  min-height: 100vh;
  font-family: 'Poppins', sans-serif;
}

.heading {
  text-align: center;
  font-size: 36px;
  margin-bottom: 20px;
  color: #2c3e50;
  font-weight: bold;
}

.filters {
  display: flex;
  justify-content: center;
  margin-bottom: 20px;
}

.location-select {
  padding: 10px 16px;
  border-radius: 8px;
  font-size: 16px;
  border: 1px solid #ccc;
  outline: none;
  transition: 0.3s;
}

.location-select:hover {
  border-color: #0073e6;
}

.loading,
.error {
  text-align: center;
  font-size: 22px;
  color: #888;
}

.jobs-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 24px;
  margin-top: 30px;
}

.job-card {
  background: white;
  padding: 20px;
  border-radius: 16px;
  box-shadow: 0 4px 12px rgba(0,0,0,0.1);
  transition: 0.3s ease;
  text-align: center;
}

.job-card:hover {
  transform: scale(1.03);
  box-shadow: 0 8px 24px rgba(0,0,0,0.15);
}

.job-card h2 {
  font-size: 24px;
  margin-bottom: 8px;
  color: #333;
}

.job-card p {
  font-size: 18px;
  color: #555;
}

.apply-btn {
  margin-top: 12px;
  padding: 10px 20px;
  background-color: #0073e6;
  color: white;
  border-radius: 8px;
  text-decoration: none;
  display: inline-block;
  transition: background-color 0.3s ease;
}

.apply-btn:hover {
  background-color: #005bb5;
}
</style>

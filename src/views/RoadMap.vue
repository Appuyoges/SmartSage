<template>
  <div class="road-map">
    <h1>Road Map</h1>
    <button @click="openRoadmap">View Roadmap</button>
  </div>
</template>

<script>
export default {
  name: 'RoadMap',
  methods: {
    openRoadmap() {
      window.open('https://roadmap.sh/', '_blank');
    }
  }
}
</script>

<style scoped>
.road-map {
  padding: 20px;
  text-align: center;
}
button {
  padding: 10px 20px;
  font-size: 18px;
  background-color: #4f46e5;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
}
button:hover {
  background-color: #4338ca;
}
</style>

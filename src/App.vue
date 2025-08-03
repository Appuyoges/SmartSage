<template>
  <div id="app">
    <el-menu :default-active="$router.currentRoute.path" mode="horizontal" :router="true">
      <el-menu-item index="/">
        <SpaceButton label="Interview Copilot" />
      </el-menu-item>
      <el-menu-item index="/resumepilot">
        <SpaceButton label="Resume Pilot" />
      </el-menu-item>
      <el-menu-item index="/jobopenings">
        <SpaceButton label="Job Openings" />
      </el-menu-item>
      <el-menu-item index="/roadmap">
        <SpaceButton label="Road Map" />
      </el-menu-item>
      <el-menu-item index="/seotools">
        <SpaceButton label="SEO Tools" />
      </el-menu-item>
      <el-menu-item index="/setting">
        <SpaceButton label="Settings" />
      </el-menu-item>
    </el-menu>
    <router-view class="router_view" />
  </div>
</template>

<script setup>
import SpaceButton from '@/components/SpaceButton.vue'; // Ensure correct import path
</script>


<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  color: #2c3e50;
}

</style>
<script>
import {mapGetters} from 'vuex';

export default {
  name: 'App',
  props: {},
  computed: {},
  beforeMount() {
  },
  mounted() {

  },
  data() {
    return {
      activeIndex: "/"
    }
  },
  methods: {}


}

</script>
<style>
.router_view {
  margin-top: 10px;
}
</style>
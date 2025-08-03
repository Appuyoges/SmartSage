<template>
    <div class="resume-pilot">
      <h1>Resume Pilot</h1>
  
      <iframe 
        src="https://atsresume.vercel.app/"
        width="100%"
        height="800px"
        frameborder="0"
        allowfullscreen
      ></iframe>
  
    </div>
  </template>
  
  <script>
  export default {
    name: 'ResumePilot'
  }
  </script>
  
  <style scoped>
  .resume-pilot {
    padding: 20px;
  }
  iframe {
    border: none;
    width: 100%;
    height: 90vh;
  }
  </style>
  
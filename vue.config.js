const { defineConfig } = require('@vue/cli-service');

module.exports = defineConfig({
  transpileDependencies: true,
  publicPath: '',

  devServer: {
    open: true, // Auto open browser when starting
    proxy: {
      '/google-jobs': {
        target: 'http://localhost:8000', // Backend FastAPI server
        changeOrigin: true,
      }
    }
  }
});

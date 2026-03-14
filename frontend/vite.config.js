import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    port: 5173,
    proxy: {
      // Proxy /health/ to Django
      '/health': {
        target: 'http://localhost:8000',
        changeOrigin: true,
      },
      // Proxy /api/ to FastAPI
      '/api': {
        target: 'http://localhost:8001',
        changeOrigin: true,
      },
    },
  },
})

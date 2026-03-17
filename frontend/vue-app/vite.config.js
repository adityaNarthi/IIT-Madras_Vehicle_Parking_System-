import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import path from 'path'

export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, 'src') // ✅ tells Vite to treat "@" as /src
    }
  },
  server: {
    host:true,
    allowedHosts: ['.ngrok-free.app'],
    proxy: {
      '/api': 'http://127.0.0.1:5000'
    }
  }
})

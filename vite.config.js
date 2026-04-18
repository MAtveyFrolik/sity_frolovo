import { resolve } from 'path'
import { defineConfig } from 'vite'

export default defineConfig({
  build: {
    rollupOptions: {
      input: {
        main: resolve(__dirname, 'index.html'),
        about: resolve(__dirname, 'about.html'),
        events: resolve(__dirname, 'events.html'),
        attractions: resolve(__dirname, 'attractions.html'),
        enterprises: resolve(__dirname, 'enterprises.html'),
        documents: resolve(__dirname, 'documents.html'),
        profile: resolve(__dirname, 'profile.html'),
      },
    },
  },
})

<template>
  <div class="api-status">
    <div class="section-header">
      <h2>Service Status</h2>
      <button @click="checkAll" :disabled="loading" class="refresh-btn">
        <span v-if="loading">Checking…</span>
        <span v-else>↻ Refresh</span>
      </button>
    </div>

    <div class="services">
      <!-- Django Card -->
      <div class="card" :class="django.state">
        <div class="card-header">
          <span class="badge" :class="django.state">{{ stateLabel(django.state) }}</span>
          <h3>Django API</h3>
        </div>
        <p class="endpoint">GET /health/</p>
        <p class="port">Port 8000</p>
        <pre v-if="django.data" class="response">{{ fmt(django.data) }}</pre>
        <p v-if="django.error" class="error-msg">{{ django.error }}</p>
      </div>

      <!-- FastAPI Card -->
      <div class="card" :class="fastapi.state">
        <div class="card-header">
          <span class="badge" :class="fastapi.state">{{ stateLabel(fastapi.state) }}</span>
          <h3>FastAPI Service</h3>
        </div>
        <p class="endpoint">GET /api/ping</p>
        <p class="port">Port 8001</p>
        <pre v-if="fastapi.data" class="response">{{ fmt(fastapi.data) }}</pre>
        <p v-if="fastapi.error" class="error-msg">{{ fastapi.error }}</p>
      </div>
    </div>

    <p class="last-checked" v-if="lastChecked">Last checked: {{ lastChecked }}</p>
  </div>
</template>

<script>
import axios from 'axios'

const initial = () => ({ state: 'idle', data: null, error: null })

export default {
  name: 'ApiStatus',
  data() {
    return {
      loading: false,
      django: initial(),
      fastapi: initial(),
      lastChecked: null,
    }
  },
  mounted() {
    this.checkAll()
  },
  methods: {
    async checkAll() {
      this.loading = true
      this.django = { ...initial(), state: 'loading' }
      this.fastapi = { ...initial(), state: 'loading' }

      await Promise.allSettled([
        this.checkDjango(),
        this.checkFastAPI(),
      ])

      this.loading = false
      this.lastChecked = new Date().toLocaleTimeString()
    },

    async checkDjango() {
      try {
        const res = await axios.get('/health/', { timeout: 5000 })
        this.django = { state: 'online', data: res.data, error: null }
      } catch (err) {
        this.django = { state: 'offline', data: null, error: err.message }
      }
    },

    async checkFastAPI() {
      try {
        const res = await axios.get('/api/ping', { timeout: 5000 })
        this.fastapi = { state: 'online', data: res.data, error: null }
      } catch (err) {
        this.fastapi = { state: 'offline', data: null, error: err.message }
      }
    },

    fmt(data) {
      return JSON.stringify(data, null, 2)
    },

    stateLabel(state) {
      return { idle: 'Idle', loading: 'Checking…', online: 'Online', offline: 'Offline' }[state] ?? state
    },
  },
}
</script>

<style scoped>
.api-status {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
}

.section-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.section-header h2 {
  font-size: 1.4rem;
  color: #2c3e50;
}

.refresh-btn {
  padding: 0.45rem 1.1rem;
  background: #1a73e8;
  color: white;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.9rem;
  font-weight: 500;
  transition: background 0.2s, opacity 0.2s;
}

.refresh-btn:hover:not(:disabled) {
  background: #1558c0;
}

.refresh-btn:disabled {
  opacity: 0.55;
  cursor: not-allowed;
}

.services {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
}

@media (max-width: 560px) {
  .services {
    grid-template-columns: 1fr;
  }
}

.card {
  background: white;
  border: 2px solid #e0e6ef;
  border-radius: 10px;
  padding: 1.25rem;
  transition: border-color 0.3s, box-shadow 0.3s;
}

.card.online {
  border-color: #27ae60;
  box-shadow: 0 0 0 3px rgba(39, 174, 96, 0.1);
}

.card.offline {
  border-color: #e74c3c;
  box-shadow: 0 0 0 3px rgba(231, 76, 60, 0.1);
}

.card.loading {
  border-color: #f39c12;
}

.card-header {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  margin-bottom: 0.6rem;
}

.card-header h3 {
  font-size: 1rem;
  font-weight: 600;
}

.badge {
  font-size: 0.7rem;
  font-weight: 700;
  text-transform: uppercase;
  padding: 0.15rem 0.45rem;
  border-radius: 999px;
  letter-spacing: 0.5px;
}

.badge.online  { background: #d4edda; color: #155724; }
.badge.offline { background: #f8d7da; color: #721c24; }
.badge.loading { background: #fff3cd; color: #856404; }
.badge.idle    { background: #e2e3e5; color: #383d41; }

.endpoint {
  font-family: 'Fira Code', 'Courier New', monospace;
  font-size: 0.82rem;
  color: #555;
  background: #f5f7fa;
  padding: 0.2rem 0.5rem;
  border-radius: 4px;
  display: inline-block;
  margin-bottom: 0.2rem;
}

.port {
  font-size: 0.78rem;
  color: #999;
  margin-bottom: 0.5rem;
}

.response {
  margin-top: 0.75rem;
  padding: 0.75rem;
  background: #f8f9fa;
  border: 1px solid #e9ecef;
  border-radius: 6px;
  font-size: 0.78rem;
  font-family: 'Fira Code', monospace;
  overflow-x: auto;
  color: #2c3e50;
  line-height: 1.5;
}

.error-msg {
  margin-top: 0.5rem;
  font-size: 0.82rem;
  color: #c0392b;
}

.last-checked {
  font-size: 0.78rem;
  color: #aaa;
  text-align: right;
}
</style>

<template>
  <div id="app">
    <header class="app-header">
      <h1>LTI Project</h1>
      <p>Full-stack application · Vue 3 + Django + FastAPI + PostgreSQL</p>
    </header>
    <main>
      <ApiStatus />
    </main>
    <footer class="app-footer">
      <p>Frontend: <code>localhost:5173</code> &nbsp;|&nbsp; Django: <code>localhost:8000</code> &nbsp;|&nbsp; FastAPI: <code>localhost:8001</code></p>
    </footer>
  </div>
</template>

<script>
import ApiStatus from './components/ApiStatus.vue'

export default {
  name: 'App',
  components: { ApiStatus },
}
</script>

<style>
*,
*::before,
*::after {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, sans-serif;
  background: #f0f4f8;
  color: #2c3e50;
  min-height: 100vh;
}

#app {
  display: flex;
  flex-direction: column;
  min-height: 100vh;
}

.app-header {
  background: linear-gradient(135deg, #1a73e8, #0d47a1);
  color: white;
  text-align: center;
  padding: 3rem 2rem 2rem;
}

.app-header h1 {
  font-size: 2.5rem;
  font-weight: 700;
  margin-bottom: 0.5rem;
  letter-spacing: -0.5px;
}

.app-header p {
  font-size: 1rem;
  opacity: 0.85;
}

main {
  flex: 1;
  max-width: 860px;
  width: 100%;
  margin: 0 auto;
  padding: 2rem 1.5rem;
}

.app-footer {
  text-align: center;
  padding: 1rem;
  font-size: 0.8rem;
  color: #888;
  border-top: 1px solid #e0e6ef;
  background: white;
}

.app-footer code {
  font-family: 'Fira Code', monospace;
  background: #f0f4f8;
  padding: 0.1rem 0.3rem;
  border-radius: 3px;
  font-size: 0.78rem;
}
</style>

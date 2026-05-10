<template>
  <div class="farm-dashboard">
    <h2>{{ farm.name }}</h2>
    <p>{{ farm.description }}</p>
    <p>Location: {{ farm.location }}</p>

    <h3>Sensors</h3>
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Type</th>
          <th>Value</th>
          <th>Unit</th>
          <th>Last Updated</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="sensor in sensors" :key="sensor.id">
          <td>{{ sensor.id }}</td>
          <td>{{ sensor.type }}</td>
          <td>{{ sensor.value }}</td>
          <td>{{ sensor.unit }}</td>
          <td>{{ formatDate(sensor.last_updated) }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const farm = ref({})
const sensors = ref([])

const fetchFarmInfo = async () => {
  try {
    const res = await axios.get('/farm')
    farm.value = res.data
  } catch (e) {
    console.error('Failed to fetch farm info', e)
  }
}

const fetchSensors = async () => {
  try {
    const res = await axios.get('/sensors')
    sensors.value = res.data
  } catch (e) {
    console.error('Failed to fetch sensors', e)
  }
}

const formatDate = (iso) => {
  const d = new Date(iso)
  return d.toLocaleString()
}

onMounted(() => {
  fetchFarmInfo()
  fetchSensors()
})
</script>

<style scoped>
.farm-dashboard {
  max-width: 800px;
  margin: auto;
}

table {
  width: 100%;
  border-collapse: collapse;
  margin-top: 1rem;
}

th, td {
  border: 1px solid #ddd;
  padding: 8px;
}

th {
  background-color: #f2f2f2;
}
</style>
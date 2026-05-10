import { createApp } from 'vue'
import App from './App.vue'
import axios from 'axios'

// Set base URL for Axios
axios.defaults.baseURL = '/api'

createApp(App).mount('#app')
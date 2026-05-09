# frontend/views/HomeView.vue
<template>
  <div>
    <h1>Travel Planner</h1>
    <div v-if="products.length === 0">No products available.</div>
    <div v-else>
      <TravelProductCard v-for="p in products" :key="p.id" :product="p" />
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import TravelProductCard from '@/components/TravelProductCard.vue'

const products = ref([])

async function fetchProducts() {
  const res = await fetch('http://localhost:8000/products/')
  products.value = await res.json()
}

onMounted(fetchProducts)
</script>

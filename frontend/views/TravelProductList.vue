<template>
  <div class="product-list-page">
    <h1>여행 상품 목록</h1>
    <div class="search-bar">
      <input v-model="searchQuery" placeholder="상품명으로 검색" />
      <button @click="fetchProducts">검색</button>
    </div>
    <div class="product-grid">
      <TravelProductCard
        v-for="product in products"
        :key="product.id"
        :product="product"
        @view="viewProduct"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import axios from 'axios';
import TravelProductCard from '@/components/TravelProductCard.vue';
import { useRouter } from 'vue-router';

interface TravelProduct {
  id: string;
  title: string;
  shortDescription: string;
  imageUrl: string;
  price: number;
}

const router = useRouter();
const products = ref<TravelProduct[]>([]);
const searchQuery = ref('');

async function fetchProducts() {
  try {
    const response = await axios.get('/api/travel-products', {
      params: { q: searchQuery.value }
    });
    products.value = response.data;
  } catch (e) {
    console.error(e);
  }
}

function viewProduct(id: string) {
  router.push({ name: 'ProductDetail', params: { id } });
}

onMounted(() => {
  fetchProducts();
});
</script>

<style scoped>
.product-list-page {
  padding: 20px;
}
.search-bar {
  margin-bottom: 20px;
}
.search-bar input {
  padding: 8px;
  width: 200px;
  margin-right: 8px;
}
.product-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
}
</style>

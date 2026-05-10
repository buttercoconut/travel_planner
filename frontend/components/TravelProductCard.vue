<template>
  <div class="travel-product-card">
    <img :src="product.imageUrl" alt="{{ product.title }}" class="product-image" />
    <h3>{{ product.title }}</h3>
    <p>{{ product.shortDescription }}</p>
    <p class="price">{{ formatPrice(product.price) }}</p>
    <button @click="viewDetails">자세히 보기</button>
  </div>
</template>

<script setup lang="ts">
import { defineProps, defineEmits } from 'vue';

interface TravelProduct {
  id: string;
  title: string;
  shortDescription: string;
  imageUrl: string;
  price: number;
}

const props = defineProps<{
  product: TravelProduct;
}>();
const emit = defineEmits<['view']>();

function viewDetails() {
  emit('view', props.product.id);
}

function formatPrice(value: number) {
  return new Intl.NumberFormat('ko-KR', { style: 'currency', currency: 'KRW' }).format(value);
}
</script>

<style scoped>
.travel-product-card {
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  padding: 16px;
  text-align: center;
  transition: box-shadow 0.2s;
}
.travel-product-card:hover {
  box-shadow: 0 4px 12px rgba(0,0,0,0.1);
}
.product-image {
  width: 100%;
  height: 150px;
  object-fit: cover;
  border-radius: 4px;
}
.price {
  font-weight: bold;
  margin-top: 8px;
}
</style>

# Frontend Vue3 component for Travel Product Card
<template>
  <div class="product-card">
    <h3>{{ product.name }}</h3>
    <p>{{ product.description }}</p>
    <p>Price: ${{ product.price }}</p>
    <div class="tags">
      <span v-for="tag in product.tags" :key="tag" class="tag">{{ tag }}</span>
    </div>
    <button @click="viewDetails">View Details</button>
  </div>
</template>

<script setup lang="ts">
import { defineProps, defineEmits } from 'vue';

interface Product {
  id: number;
  name: string;
  description?: string;
  price: number;
  tags: string[];
  details: Record<string, any>;
}

const props = defineProps<{ product: Product }>();
const emit = defineEmits(['view']);

function viewDetails() {
  emit('view', props.product.id);
}
</script>

<style scoped>
.product-card {
  border: 1px solid #ccc;
  padding: 1rem;
  border-radius: 8px;
  margin-bottom: 1rem;
}
.tag {
  background: #e0e0e0;
  padding: 0.2rem 0.5rem;
  margin-right: 0.3rem;
  border-radius: 4px;
}
</style>

<template>
  <router-view />
</template>

<script setup lang="ts">
import { createRouter, createWebHistory } from 'vue-router';
import Home from '@/views/Home.vue';
import TravelProductList from '@/views/TravelProductList.vue';
import Booking from '@/views/Booking.vue';

const routes = [
  { path: '/', name: 'Home', component: Home },
  { path: '/products', name: 'ProductList', component: TravelProductList },
  { path: '/booking', name: 'Booking', component: Booking },
  // Future routes for product detail, review, etc.
];

export const router = createRouter({
  history: createWebHistory(),
  routes
});

export default router;
</script>

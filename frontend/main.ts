<template>
  <router-view />
</template>

<script setup lang="ts">
import { createApp } from 'vue';
import App from './App.vue';
import { router } from './router/index';

const app = createApp(App);
app.use(router);
app.mount('#app');
</script>

<template>
  <div class="home-page">
    <h1>여행 플래너에 오신 것을 환영합니다!</h1>
    <p>여행 상품을 검색하고 예약하세요.</p>
    <router-link to="/products" class="btn-primary">상품 목록 보기</router-link>
  </div>
</template>

<script setup lang="ts">
// No script needed for static home page
</script>

<style scoped>
.home-page {
  text-align: center;
  margin-top: 50px;
}
.btn-primary {
  display: inline-block;
  padding: 10px 20px;
  background-color: #42b983;
  color: white;
  border-radius: 4px;
  text-decoration: none;
}
.btn-primary:hover {
  background-color: #369870;
}
</style>

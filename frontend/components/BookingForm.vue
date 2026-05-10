<template>
  <div class="booking-form">
    <h2>예약하기</h2>
    <form @submit.prevent="submitBooking">
      <div class="field">
        <label for="name">이름</label>
        <input id="name" v-model="form.name" required />
      </div>
      <div class="field">
        <label for="email">이메일</label>
        <input id="email" type="email" v-model="form.email" required />
      </div>
      <div class="field">
        <label for="productId">상품 ID</label>
        <input id="productId" v-model="form.productId" required />
      </div>
      <div class="field">
        <label for="date">여행 날짜</label>
        <input id="date" type="date" v-model="form.date" required />
      </div>
      <button type="submit">예약 완료</button>
    </form>
  </div>
</template>

<script setup lang="ts">
import { reactive } from 'vue';
import axios from 'axios';

const form = reactive({
  name: '',
  email: '',
  productId: '',
  date: ''
});

async function submitBooking() {
  try {
    const response = await axios.post('/api/bookings', form);
    alert('예약이 완료되었습니다!');
    // reset form
    form.name = '';
    form.email = '';
    form.productId = '';
    form.date = '';
  } catch (e) {
    console.error(e);
    alert('예약 중 오류가 발생했습니다.');
  }
}
</script>

<style scoped>
.booking-form {
  max-width: 400px;
  margin: 0 auto;
  padding: 20px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
}
.field {
  margin-bottom: 12px;
}
label {
  display: block;
  margin-bottom: 4px;
}
input {
  width: 100%;
  padding: 8px;
  border: 1px solid #ccc;
  border-radius: 4px;
}
button {
  width: 100%;
  padding: 10px;
  background-color: #42b983;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}
button:hover {
  background-color: #369870;
}
</style>

<template>
  <div class="review-form">
    <h2>리뷰 남기기</h2>
    <form @submit.prevent="submitReview">
      <div class="field">
        <label for="productId">상품 ID</label>
        <input id="productId" v-model="form.productId" required />
      </div>
      <div class="field">
        <label for="rating">별점 (1-5)</label>
        <input id="rating" type="number" min="1" max="5" v-model.number="form.rating" required />
      </div>
      <div class="field">
        <label for="comment">리뷰 내용</label>
        <textarea id="comment" v-model="form.comment" rows="4" required />
      </div>
      <button type="submit">리뷰 등록</button>
    </form>
  </div>
</template>

<script setup lang="ts">
import { reactive } from 'vue';
import axios from 'axios';

const form = reactive({
  productId: '',
  rating: 5,
  comment: ''
});

async function submitReview() {
  try {
    const response = await axios.post('/api/reviews', form);
    alert('리뷰가 등록되었습니다!');
    // reset form
    form.productId = '';
    form.rating = 5;
    form.comment = '';
  } catch (e) {
    console.error(e);
    alert('리뷰 등록 중 오류가 발생했습니다.');
  }
}
</script>

<style scoped>
.review-form {
  max-width: 500px;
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
input, textarea {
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

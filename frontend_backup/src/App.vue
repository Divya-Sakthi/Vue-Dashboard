<template>
  <div style="text-align:center; margin-top:50px;">
    <h1>My First Vue App 🚀</h1>
    <p>{{ message }}</p>
    <button @click="changeMessage">Click Me</button>
  </div>
</template>

<script setup>
import { ref } from 'vue'

const message = ref('Hello Vue!')

const changeMessage = () => {
  message.value = 'Vue is working perfectly 🎉'
}
</script>
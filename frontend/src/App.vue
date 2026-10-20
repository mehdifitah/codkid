<template>
  <RouterView />
  <PwaInstallPrompt />
</template>

<script setup lang="ts">
import { RouterView } from 'vue-router'
import PwaInstallPrompt from './components/PwaInstallPrompt.vue'
</script>

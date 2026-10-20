<template>
  <div class="w-full space-y-2 text-xs font-sans" aria-live="polite">
    <!-- Strength Bar and Label -->
    <div class="flex items-center justify-between font-bold">
      <span class="text-[#9ad1de] uppercase tracking-wider text-[11px]">{{ t('password_strength') }}</span>
      <span :class="labelClass" class="transition-colors duration-200 text-xs">
        {{ labelText }}
      </span>
    </div>

    <!-- Visual Progress Meter (3-stage: Weak [red], Moderate [amber], Strong [green]) -->
    <div 
      class="h-2 w-full bg-slate-900/60 rounded-full overflow-hidden flex gap-1 p-0.5"
      role="progressbar"
      :aria-valuenow="score"
      aria-valuemin="0"
      aria-valuemax="3"
      :aria-label="t('password_strength')"
    >
      <div 
        v-for="step in 3" 
        :key="step"
        class="h-full flex-1 rounded-full transition-all duration-300"
        :class="step <= score ? barColorClass : 'bg-slate-700/40'"
      ></div>
    </div>

    <!-- Criteria Checklist -->
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-x-2 gap-y-1 pt-1 text-[11px]">
      <!-- 1. Length -->
      <div class="flex items-center gap-1.5 transition-colors" :class="lengthValid ? 'text-emerald-400 font-semibold' : 'text-slate-400'">
        <span class="inline-block w-3.5 text-center">{{ lengthValid ? '✓' : '○' }}</span>
        <span>{{ t('password_req_length') }}</span>
      </div>

      <!-- 2. Uppercase & Lowercase -->
      <div class="flex items-center gap-1.5 transition-colors" :class="casesValid ? 'text-emerald-400 font-semibold' : 'text-slate-400'">
        <span class="inline-block w-3.5 text-center">{{ casesValid ? '✓' : '○' }}</span>
        <span>{{ t('password_req_cases') }}</span>
      </div>

      <!-- 3. Numbers -->
      <div class="flex items-center gap-1.5 transition-colors" :class="numbersValid ? 'text-emerald-400 font-semibold' : 'text-slate-400'">
        <span class="inline-block w-3.5 text-center">{{ numbersValid ? '✓' : '○' }}</span>
        <span>{{ t('password_req_numbers') }}</span>
      </div>

      <!-- 4. Symbols / Spaces -->
      <div class="flex items-center gap-1.5 transition-colors" :class="symbolsValid ? 'text-emerald-400 font-semibold' : 'text-slate-400'">
        <span class="inline-block w-3.5 text-center">{{ symbolsValid ? '✓' : '○' }}</span>
        <span>{{ t('password_req_symbols') }}</span>
      </div>

      <!-- 5. Password Confirmation (when present) -->
      <div 
        v-if="confirmation !== undefined" 
        class="flex items-center gap-1.5 sm:col-span-2 transition-colors font-semibold"
        :class="matchesConfirmation ? 'text-emerald-400' : (confirmation.length > 0 ? 'text-amber-400' : 'text-slate-400')"
      >
        <span class="inline-block w-3.5 text-center">{{ matchesConfirmation ? '✓' : (confirmation.length > 0 ? '!' : '○') }}</span>
        <span>{{ matchesConfirmation ? t('password_match') : (confirmation.length > 0 ? t('password_mismatch') : t('password_req_match')) }}</span>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useI18n } from 'vue-i18n'

const props = defineProps<{
  password: string
  confirmation?: string
}>()

const { t } = useI18n()

const commonPasswords = [
  'password1234', 'password12345', 'password123456', '123456789012', 
  'qwertyuiop12', 'letmein12345', 'letmein123456', 'passwordpassword',
  'codekid123456', 'administrator', 'admin1234567'
]

const p = computed(() => props.password || '')

const lengthValid = computed(() => p.value.length >= 12)
const casesValid = computed(() => /[a-z]/.test(p.value) && /[A-Z]/.test(p.value))
const numbersValid = computed(() => /[0-9]/.test(p.value))
const symbolsValid = computed(() => /[^a-zA-Z0-9]/.test(p.value))

const matchesConfirmation = computed(() => {
  if (props.confirmation === undefined || props.confirmation.length === 0) return false
  return p.value.length > 0 && p.value === props.confirmation
})

const score = computed(() => {
  if (!p.value) return 0

  if (commonPasswords.includes(p.value.toLowerCase())) {
    return 1 // Weak
  }

  if (p.value.length < 12) {
    return 1 // Weak
  }

  // Count satisfied complexity rules
  let fulfilled = 0
  if (casesValid.value) fulfilled++
  if (numbersValid.value) fulfilled++
  if (symbolsValid.value) fulfilled++

  if (fulfilled >= 2 || p.value.length >= 16) {
    return 3 // Strong
  }

  return 2 // Moderate
})

const labelText = computed(() => {
  if (!p.value) return ''
  switch (score.value) {
    case 1: return t('password_weak')
    case 2: return t('password_fair')
    case 3: return t('password_strong')
    default: return ''
  }
})

const barColorClass = computed(() => {
  switch (score.value) {
    case 1: return 'bg-red-500 shadow-sm shadow-red-500/50'
    case 2: return 'bg-amber-500 shadow-sm shadow-amber-500/50'
    case 3: return 'bg-emerald-500 shadow-sm shadow-emerald-500/50'
    default: return 'bg-slate-700'
  }
})

const labelClass = computed(() => {
  switch (score.value) {
    case 1: return 'text-red-400 font-bold'
    case 2: return 'text-amber-400 font-bold'
    case 3: return 'text-emerald-400 font-bold'
    default: return 'text-slate-400'
  }
})
</script>

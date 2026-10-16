<template>
  <div class="p-6 sm:p-8 max-w-7xl mx-auto space-y-8 pb-32">
    <!-- Header -->
    <header class="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
      <div>
        <h1 class="text-3xl font-black text-neutral-900 tracking-tight">Student Journeys & Certificates</h1>
        <p class="text-neutral-500 font-medium mt-1">
          Monitor progression across Kid and Teen tracks, inspect certificates, and audit credentials.
        </p>
      </div>

      <!-- Tab Switcher -->
      <div class="inline-flex rounded-xl bg-neutral-200/80 p-1 border border-neutral-300">
        <button 
          @click="activeTab = 'journeys'" 
          :class="[
            'px-4 py-2 rounded-lg text-xs font-black uppercase tracking-wider transition-all',
            activeTab === 'journeys' ? 'bg-white text-neutral-900 shadow-sm' : 'text-neutral-600 hover:text-neutral-900'
          ]"
        >
          Student Progress ({{ journeys.length }})
        </button>
        <button 
          @click="activeTab = 'certificates'" 
          :class="[
            'px-4 py-2 rounded-lg text-xs font-black uppercase tracking-wider transition-all',
            activeTab === 'certificates' ? 'bg-white text-neutral-900 shadow-sm' : 'text-neutral-600 hover:text-neutral-900'
          ]"
        >
          Certificates ({{ certificates.length }})
        </button>
      </div>
    </header>

    <!-- Filter & Search Bar -->
    <div class="bg-white p-4 rounded-2xl shadow-sm border border-neutral-200 flex flex-col sm:flex-row gap-4 items-center justify-between">
      <div class="flex flex-wrap items-center gap-2 w-full sm:w-auto">
        <input 
          v-model="searchQuery" 
          type="text" 
          placeholder="Search student or email..." 
          class="px-4 py-2 bg-neutral-50 border border-neutral-200 rounded-lg text-sm font-medium focus:outline-none focus:ring-2 focus:ring-red-500 w-full sm:w-64"
        />
        <select v-model="filterTrack" class="px-3 py-2 bg-neutral-50 border border-neutral-200 rounded-lg text-xs font-bold uppercase tracking-wider">
          <option value="all">All Tracks</option>
          <option value="kid">Kid Track (7–10)</option>
          <option value="teen">Teen Track (11–14)</option>
        </select>
        <select v-if="activeTab === 'journeys'" v-model="filterCompletion" class="px-3 py-2 bg-neutral-50 border border-neutral-200 rounded-lg text-xs font-bold uppercase tracking-wider">
          <option value="all">All Status</option>
          <option value="completed">Completed (100%)</option>
          <option value="in_progress">In Progress</option>
        </select>
      </div>

      <button @click="loadData" class="px-3 py-2 text-xs font-bold text-neutral-600 hover:text-neutral-900 border border-neutral-200 rounded-lg hover:bg-neutral-50 transition shrink-0">
        🔄 Refresh Data
      </button>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="text-center py-20 text-neutral-500 font-bold animate-pulse">
      Loading learning journey records...
    </div>

    <!-- TAB 1: Student Journeys Table -->
    <div v-else-if="activeTab === 'journeys'" class="bg-white rounded-2xl shadow-sm border border-neutral-200 overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse">
          <thead>
            <tr class="bg-neutral-50 border-b border-neutral-200 text-xs font-bold text-neutral-500 uppercase tracking-widest">
              <th class="p-4 pl-6">Student</th>
              <th class="p-4">Curriculum Track</th>
              <th class="p-4">Progression</th>
              <th class="p-4">XP</th>
              <th class="p-4">Journey Status</th>
              <th class="p-4 text-right pr-6">Certificate</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-neutral-100">
            <tr v-for="j in filteredJourneys" :key="j.user_id" class="hover:bg-neutral-50 transition-colors">
              <td class="p-4 pl-6">
                <div class="font-bold text-neutral-800">{{ j.name }}</div>
                <div class="text-xs text-neutral-500">{{ j.email }}</div>
              </td>
              <td class="p-4">
                <span :class="[
                  'px-2.5 py-1 rounded-md text-[10px] font-black uppercase tracking-wider',
                  j.age_group === 'teen' ? 'bg-indigo-100 text-indigo-700' : 'bg-sky-100 text-sky-700'
                ]">
                  {{ j.age_group === 'teen' ? 'Teen (16 Levels)' : 'Kid (12 Levels)' }}
                </span>
              </td>
              <td class="p-4">
                <div class="flex items-center gap-3">
                  <div class="w-24 bg-neutral-200 rounded-full h-2 overflow-hidden">
                    <div class="h-full bg-gradient-to-r from-cyan-500 to-indigo-600 rounded-full"
                         :style="{ width: `${j.percentage}%` }"></div>
                  </div>
                  <span class="text-xs font-bold text-neutral-700">
                    {{ j.completed_levels_count }}/{{ j.total_levels_count }} ({{ j.percentage }}%)
                  </span>
                </div>
              </td>
              <td class="p-4 text-xs font-bold text-amber-600 font-mono">
                ⚡ {{ j.xp }}
              </td>
              <td class="p-4">
                <span v-if="j.is_completed" class="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-[10px] font-black uppercase tracking-wider bg-emerald-100 text-emerald-800">
                  <span>✓ Finished</span>
                </span>
                <span v-else class="inline-flex items-center gap-1 px-2.5 py-1 rounded-full text-[10px] font-bold uppercase tracking-wider bg-neutral-100 text-neutral-600">
                  <span>In Progress</span>
                </span>
              </td>
              <td class="p-4 text-right pr-6">
                <template v-if="j.certificate">
                  <div class="inline-flex items-center gap-2">
                    <span class="text-[10px] font-mono font-bold px-2 py-1 rounded bg-neutral-100 text-neutral-700">
                      {{ j.certificate.certificate_id }}
                    </span>
                    <button @click="downloadCertPdf(j.certificate.id, j.certificate.certificate_id)" 
                            class="px-2.5 py-1 rounded bg-indigo-50 hover:bg-indigo-100 text-indigo-700 text-xs font-bold transition">
                      PDF
                    </button>
                    <RouterLink :to="`/verify/${j.certificate.certificate_id}`" target="_blank"
                               class="px-2.5 py-1 rounded bg-neutral-100 hover:bg-neutral-200 text-neutral-700 text-xs font-bold transition">
                      Verify
                    </RouterLink>
                  </div>
                </template>
                <span v-else-if="j.is_completed" class="text-xs font-bold text-emerald-600">
                  Eligible (Unclaimed)
                </span>
                <span v-else class="text-xs text-neutral-400">
                  Locked
                </span>
              </td>
            </tr>
            <tr v-if="filteredJourneys.length === 0">
              <td colspan="6" class="p-8 text-center text-neutral-500 font-medium text-sm">
                No matching student learning records found.
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- TAB 2: Certificates Table -->
    <div v-else class="bg-white rounded-2xl shadow-sm border border-neutral-200 overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse">
          <thead>
            <tr class="bg-neutral-50 border-b border-neutral-200 text-xs font-bold text-neutral-500 uppercase tracking-widest">
              <th class="p-4 pl-6">Certificate ID</th>
              <th class="p-4">Student</th>
              <th class="p-4">Track</th>
              <th class="p-4">Issued Date</th>
              <th class="p-4">Status</th>
              <th class="p-4 text-right pr-6">Actions</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-neutral-100">
            <tr v-for="cert in filteredCertificates" :key="cert.id" class="hover:bg-neutral-50 transition-colors">
              <td class="p-4 pl-6 font-mono text-xs font-bold text-neutral-800">
                {{ cert.certificate_id }}
              </td>
              <td class="p-4">
                <div class="font-bold text-neutral-800">{{ cert.student_name }}</div>
                <div class="text-xs text-neutral-500">{{ cert.user?.email || 'Student ID: ' + cert.user_id }}</div>
              </td>
              <td class="p-4 text-xs font-medium text-neutral-700">
                <span :class="[
                  'px-2 py-0.5 rounded text-[10px] font-black uppercase',
                  cert.learning_path === 'teen' ? 'bg-indigo-100 text-indigo-700' : 'bg-sky-100 text-sky-700'
                ]">
                  {{ cert.learning_path }}
                </span>
                <div class="text-[11px] text-neutral-500 mt-0.5">{{ cert.path_title }}</div>
              </td>
              <td class="p-4 text-xs text-neutral-600">
                {{ new Date(cert.issued_at).toLocaleDateString() }}
              </td>
              <td class="p-4">
                <span v-if="cert.status === 'active'" class="px-2.5 py-1 rounded-full text-[10px] font-black uppercase bg-emerald-100 text-emerald-800">
                  Active
                </span>
                <span v-else class="px-2.5 py-1 rounded-full text-[10px] font-black uppercase bg-rose-100 text-rose-800" :title="cert.revoked_reason">
                  Revoked
                </span>
              </td>
              <td class="p-4 text-right pr-6 space-x-2">
                <button @click="downloadCertPdf(cert.id, cert.certificate_id)" 
                        class="px-3 py-1.5 rounded-lg bg-indigo-50 hover:bg-indigo-100 text-indigo-700 text-xs font-bold transition">
                  ⬇ Download PDF
                </button>
                <RouterLink :to="`/verify/${cert.certificate_id}`" target="_blank"
                           class="px-3 py-1.5 rounded-lg bg-neutral-100 hover:bg-neutral-200 text-neutral-700 text-xs font-bold transition inline-block">
                  Verify Page
                </RouterLink>
                <button v-if="cert.status === 'active'" @click="openRevokeModal(cert)"
                        class="px-3 py-1.5 rounded-lg bg-rose-50 hover:bg-rose-100 text-rose-700 text-xs font-bold transition border border-rose-200">
                  Revoke
                </button>
              </td>
            </tr>
            <tr v-if="filteredCertificates.length === 0">
              <td colspan="6" class="p-8 text-center text-neutral-500 font-medium text-sm">
                No issued certificates found matching filters.
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Revoke Reason Modal -->
    <div v-if="showRevokeModal" class="fixed inset-0 bg-neutral-900/50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-white rounded-2xl p-6 sm:p-8 max-w-md w-full shadow-2xl border border-neutral-200">
        <h2 class="text-xl font-black text-rose-600 mb-2">Revoke Certificate</h2>
        <p class="text-xs text-neutral-600 mb-4">
          Are you sure you want to revoke certificate <strong class="font-mono">{{ certToRevoke?.certificate_id }}</strong> issued to <strong>{{ certToRevoke?.student_name }}</strong>?
        </p>

        <form @submit.prevent="submitRevocation" class="space-y-4">
          <div>
            <label class="block text-xs font-bold text-neutral-500 uppercase tracking-widest mb-1">
              Revocation Reason (Required)
            </label>
            <textarea 
              v-model="revokeReason" 
              rows="3" 
              required 
              minlength="5"
              placeholder="Provide justification (e.g. Account reset, test issuance, academic audit)..."
              class="w-full px-3 py-2 bg-neutral-50 border border-neutral-200 rounded-lg text-sm font-medium focus:ring-2 focus:ring-rose-500 focus:outline-none"
            ></textarea>
          </div>

          <div class="flex justify-end gap-3 pt-2">
            <button type="button" @click="showRevokeModal = false" class="px-4 py-2 font-bold text-neutral-500 hover:text-neutral-700 text-xs uppercase tracking-wider">
              Cancel
            </button>
            <button type="submit" :disabled="submittingRevoke" class="px-5 py-2 bg-rose-600 hover:bg-rose-500 text-white font-bold rounded-lg text-xs uppercase tracking-wider shadow-lg shadow-rose-600/20 disabled:opacity-50">
              {{ submittingRevoke ? 'Revoking...' : 'Confirm Revoke' }}
            </button>
          </div>
        </form>
      </div>
    </div>

  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import api from '../services/api'

const activeTab = ref<'journeys' | 'certificates'>('journeys')
const loading = ref(true)

const journeys = ref<any[]>([])
const certificates = ref<any[]>([])

const searchQuery = ref('')
const filterTrack = ref('all')
const filterCompletion = ref('all')

const showRevokeModal = ref(false)
const certToRevoke = ref<any>(null)
const revokeReason = ref('')
const submittingRevoke = ref(false)

const loadData = async () => {
  loading.value = true
  try {
    const [jRes, cRes] = await Promise.all([
      api.get('/admin/journeys'),
      api.get('/admin/certificates')
    ])
    journeys.value = jRes.data
    certificates.value = cRes.data
  } catch (e) {
    console.error('Error loading admin journey data:', e)
  } finally {
    loading.value = false
  }
}

const filteredJourneys = computed(() => {
  return journeys.value.filter(j => {
    const matchesSearch = !searchQuery.value || 
      j.name.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
      j.email.toLowerCase().includes(searchQuery.value.toLowerCase())
    
    const matchesTrack = filterTrack.value === 'all' || j.age_group === filterTrack.value
    const matchesComp = filterCompletion.value === 'all' || 
      (filterCompletion.value === 'completed' ? j.is_completed : !j.is_completed)

    return matchesSearch && matchesTrack && matchesComp
  })
})

const filteredCertificates = computed(() => {
  return certificates.value.filter(c => {
    const matchesSearch = !searchQuery.value || 
      c.student_name.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
      c.certificate_id.toLowerCase().includes(searchQuery.value.toLowerCase())
    
    const matchesTrack = filterTrack.value === 'all' || c.learning_path === filterTrack.value
    return matchesSearch && matchesTrack
  })
})

const downloadCertPdf = async (id: number, certId: string) => {
  try {
    const res = await api.get(`/certificates/${id}/download`, { responseType: 'blob' })
    const blob = new Blob([res.data], { type: 'application/pdf' })
    const link = document.createElement('a')
    link.href = window.URL.createObjectURL(blob)
    link.download = `CodeKid-Certificate-${certId}.pdf`
    link.click()
    window.URL.revokeObjectURL(link.href)
  } catch (e) {
    alert('Failed to download certificate PDF.')
  }
}

const openRevokeModal = (cert: any) => {
  certToRevoke.value = cert
  revokeReason.value = ''
  showRevokeModal.value = true
}

const submitRevocation = async () => {
  if (!certToRevoke.value || !revokeReason.value) return
  submittingRevoke.value = true
  try {
    await api.post(`/admin/certificates/${certToRevoke.value.id}/revoke`, {
      reason: revokeReason.value
    })
    showRevokeModal.value = false
    await loadData()
  } catch (e) {
    alert('Failed to revoke certificate.')
  } finally {
    submittingRevoke.value = false
  }
}

onMounted(loadData)
</script>

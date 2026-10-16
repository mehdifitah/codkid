<template>
  <div class="p-8 max-w-6xl mx-auto space-y-8 pb-32">
    <header class="flex justify-between items-end">
      <div>
        <h1 class="text-3xl font-black text-neutral-900 tracking-tight">User Management</h1>
        <p class="text-neutral-500 font-medium mt-1">Create, edit, and deactivate accounts.</p>
      </div>
      <button @click="openCreateModal" class="px-5 py-2.5 bg-red-600 hover:bg-red-500 text-white font-bold rounded-lg shadow-lg shadow-red-600/20 transition-all">
        + Create User
      </button>
    </header>

    <div v-if="loading" class="text-center py-20 text-neutral-500 font-bold animate-pulse">Loading users...</div>

    <div v-else class="bg-white rounded-2xl shadow-sm border border-neutral-200 overflow-hidden">
      <div class="overflow-x-auto">
        <table class="w-full text-left border-collapse">
          <thead>
            <tr class="bg-neutral-50 border-b border-neutral-200 text-xs font-bold text-neutral-500 uppercase tracking-widest">
              <th class="p-4 pl-6">ID</th>
              <th class="p-4">Name / Email</th>
              <th class="p-4">Role</th>
              <th class="p-4">Age Group</th>
              <th class="p-4">Registered</th>
              <th class="p-4 text-right pr-6">Actions</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-neutral-100">
            <tr v-for="user in users" :key="user.id" class="hover:bg-neutral-50 transition-colors">
              <td class="p-4 pl-6 text-sm font-mono text-neutral-500">{{ user.id }}</td>
              <td class="p-4">
                <div class="font-bold text-neutral-800">{{ user.name }}</div>
                <div class="text-xs text-neutral-500">{{ user.email }}</div>
              </td>
              <td class="p-4">
                <span :class="[
                  'px-2.5 py-1 rounded-md text-[10px] font-bold uppercase tracking-widest',
                  user.role === 'admin' ? 'bg-red-100 text-red-700' : (user.role === 'teacher' ? 'bg-indigo-100 text-indigo-700' : 'bg-sky-100 text-sky-700')
                ]">{{ user.role }}</span>
              </td>
              <td class="p-4 text-sm font-medium text-neutral-600 uppercase tracking-widest text-[10px]">{{ user.age_group }}</td>
              <td class="p-4 text-xs font-medium text-neutral-500">{{ new Date(user.created_at).toLocaleDateString() }}</td>
              <td class="p-4 text-right pr-6 space-x-2">
                <button @click="openEditModal(user)" class="px-3 py-1.5 bg-neutral-100 hover:bg-neutral-200 text-neutral-700 font-bold text-xs rounded transition-colors">Edit</button>
                <button @click="deleteUser(user.id)" v-if="user.id !== auth.user?.id" class="px-3 py-1.5 bg-red-50 hover:bg-red-100 text-red-600 font-bold text-xs rounded transition-colors border border-red-100">Delete</button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Modal -->
    <div v-if="showModal" class="fixed inset-0 bg-neutral-900/50 backdrop-blur-sm flex items-center justify-center z-50 p-4">
      <div class="bg-white rounded-2xl p-8 max-w-md w-full shadow-2xl border border-neutral-200">
        <h2 class="text-2xl font-black text-neutral-900 mb-6">{{ isEditing ? 'Edit User' : 'Create User' }}</h2>
        
        <form @submit.prevent="saveUser" class="space-y-4">
          <div>
            <label class="block text-xs font-bold text-neutral-500 uppercase tracking-widest mb-1">Name</label>
            <input v-model="form.name" required class="w-full px-4 py-2 bg-neutral-50 border border-neutral-200 rounded-lg focus:ring-2 focus:ring-red-500 font-medium">
          </div>
          <div>
            <label class="block text-xs font-bold text-neutral-500 uppercase tracking-widest mb-1">Email</label>
            <input v-model="form.email" type="email" required class="w-full px-4 py-2 bg-neutral-50 border border-neutral-200 rounded-lg focus:ring-2 focus:ring-red-500 font-medium">
          </div>
          <div>
            <label class="block text-xs font-bold text-neutral-500 uppercase tracking-widest mb-1">Password <span v-if="isEditing" class="text-neutral-400 lowercase">(Leave blank to keep)</span></label>
            <input v-model="form.password" type="password" :required="!isEditing" class="w-full px-4 py-2 bg-neutral-50 border border-neutral-200 rounded-lg focus:ring-2 focus:ring-red-500 font-medium">
          </div>
          <div class="grid grid-cols-2 gap-4">
            <div>
              <label class="block text-xs font-bold text-neutral-500 uppercase tracking-widest mb-1">Role</label>
              <select v-model="form.role" class="w-full px-4 py-2 bg-neutral-50 border border-neutral-200 rounded-lg focus:ring-2 focus:ring-red-500 font-medium">
                <option value="student">Student</option>
                <option value="teacher">Teacher</option>
                <option value="admin">Admin</option>
              </select>
            </div>
            <div>
              <label class="block text-xs font-bold text-neutral-500 uppercase tracking-widest mb-1">Age Group</label>
              <select v-model="form.age_group" class="w-full px-4 py-2 bg-neutral-50 border border-neutral-200 rounded-lg focus:ring-2 focus:ring-red-500 font-medium">
                <option value="kid">7-10 (Kid)</option>
                <option value="teen">11-14 (Teen)</option>
              </select>
            </div>
          </div>
          
          <div class="flex justify-end space-x-3 pt-6">
            <button type="button" @click="showModal = false" class="px-4 py-2 font-bold text-neutral-500 hover:text-neutral-700 transition">Cancel</button>
            <button type="submit" class="px-6 py-2 bg-red-600 hover:bg-red-500 text-white font-bold rounded-lg shadow-lg shadow-red-600/20 transition-all">Save</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import api from '../services/api'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()
const users = ref<any[]>([])
const loading = ref(true)

const showModal = ref(false)
const isEditing = ref(false)
const currentId = ref<number | null>(null)

const form = ref({
  name: '',
  email: '',
  password: '',
  role: 'student',
  age_group: 'kid'
})

const fetchUsers = async () => {
  loading.value = true
  try {
    const { data } = await api.get('/admin/users')
    users.value = data
  } catch (e) {}
  loading.value = false
}

onMounted(fetchUsers)

const openCreateModal = () => {
  isEditing.value = false
  currentId.value = null
  form.value = { name: '', email: '', password: '', role: 'student', age_group: 'kid' }
  showModal.value = true
}

const openEditModal = (user: any) => {
  isEditing.value = true
  currentId.value = user.id
  form.value = { 
    name: user.name, 
    email: user.email, 
    password: '', 
    role: user.role, 
    age_group: (user.age_group === 'teen' || user.age_group === 'teens') ? 'teen' : 'kid' 
  }
  showModal.value = true
}

const saveUser = async () => {
  try {
    if (isEditing.value && currentId.value) {
      await api.put(`/admin/users/${currentId.value}`, form.value)
    } else {
      await api.post('/admin/users', form.value)
    }
    showModal.value = false
    await fetchUsers()
  } catch (e) {
    alert("Error saving user. Check data.")
  }
}

const deleteUser = async (id: number) => {
  if (confirm("Are you sure you want to completely delete this user?")) {
    try {
      await api.delete(`/admin/users/${id}`)
      await fetchUsers()
    } catch(e) {
      alert("Error deleting user.")
    }
  }
}
</script>

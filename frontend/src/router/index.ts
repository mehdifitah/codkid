import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import HomeView from '../views/HomeView.vue'
import LoginView from '../views/LoginView.vue'
import RegisterView from '../views/RegisterView.vue'
import StudentLayout from '../layouts/StudentLayout.vue'
import DashboardView from '../views/DashboardView.vue'
import LearnView from '../views/LearnView.vue'
import LevelDetailsView from '../views/LevelDetailsView.vue'
import LessonDetailsView from '../views/LessonDetailsView.vue'
import ChallengesView from '../views/ChallengesView.vue'
import ChallengeDetailsView from '../views/ChallengeDetailsView.vue'
import CodeLabView from '../views/CodeLabView.vue'
import ProjectsView from '../views/ProjectsView.vue'
import ProjectEditorView from '../views/ProjectEditorView.vue'
import CertificateView from '../views/CertificateView.vue'
import TeacherLayout from '../layouts/TeacherLayout.vue'
import TeacherDashboardView from '../views/TeacherDashboardView.vue'
import StudentDetailsView from '../views/StudentDetailsView.vue'
import AdminLayout from '../layouts/AdminLayout.vue'
import AdminDashboardView from '../views/AdminDashboardView.vue'
import AdminUsersView from '../views/AdminUsersView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/', name: 'home', component: HomeView },
    { path: '/login', name: 'login', component: LoginView, meta: { guestOnly: true } },
    { path: '/register', name: 'register', component: RegisterView, meta: { guestOnly: true } },
    {
      path: '/student',
      component: StudentLayout,
      meta: { requiresAuth: true },
      children: [
        { path: '/dashboard', name: 'dashboard', component: DashboardView },
        { path: '/learn', name: 'learn', component: LearnView },
        { path: '/learn/:levelId', name: 'levelDetails', component: LevelDetailsView },
        { path: '/learn/:levelId/lesson/:lessonId', name: 'lessonDetails', component: LessonDetailsView },
        { path: '/challenges', name: 'challenges', component: ChallengesView },
        { path: '/challenges/:id', name: 'challengeDetails', component: ChallengeDetailsView },
        { path: '/code-lab', name: 'codeLab', component: CodeLabView },
        { path: 'code-lab', redirect: '/code-lab' },
        { path: '/projects', name: 'projects', component: ProjectsView },
        { path: '/projects/:id', name: 'projectEditor', component: ProjectEditorView },
        { path: '/certificate', name: 'certificate', component: CertificateView },
        { path: '/code-games', name: 'codeGames', component: () => import('../views/CodeGamesView.vue') },
        { path: '/code-games/cube-counter', name: 'cubeCounter', component: () => import('../views/CubeCounterView.vue') },
        { path: '/code-games/loop-runner', name: 'loopRunner', component: () => import('../views/LoopRunnerView.vue') },
        { path: '/code-games/if-gate', name: 'ifGate', component: () => import('../views/IfGateView.vue') }
      ]
    },
    {
      path: '/teacher',
      component: TeacherLayout,
      meta: { requiresAuth: true },
      children: [
        { path: 'dashboard', name: 'teacherDashboard', component: TeacherDashboardView },
        { path: 'students/:id', name: 'studentDetails', component: StudentDetailsView }
      ]
    },
    {
      path: '/admin',
      component: AdminLayout,
      meta: { requiresAuth: true },
      children: [
        { path: 'dashboard', name: 'adminDashboard', component: AdminDashboardView },
        { path: 'users', name: 'adminUsers', component: AdminUsersView }
      ]
    }
  ]
})

router.beforeEach(async (to, _from, next) => {
  const auth = useAuthStore()

  if (auth.token && !auth.user) {
    await auth.fetchUser()
  }

  const isAuthenticated = auth.isAuthenticated

  if (to.meta.requiresAuth && !isAuthenticated) {
    next({ name: 'login' })
  } else if (to.meta.guestOnly && isAuthenticated) {
    if (auth.user?.role === 'admin') {
      next({ name: 'adminDashboard' })
    } else if (auth.user?.role === 'teacher') {
      next({ name: 'teacherDashboard' })
    } else {
      next({ name: 'dashboard' })
    }
  } else {
    // Basic role guarding
    if (to.path.startsWith('/admin') && auth.user?.role !== 'admin') {
      next({ name: auth.user?.role === 'teacher' ? 'teacherDashboard' : 'dashboard' })
    } else if (to.path.startsWith('/teacher') && auth.user?.role !== 'teacher' && auth.user?.role !== 'admin') {
      next({ name: auth.user?.role === 'admin' ? 'adminDashboard' : 'dashboard' })
    } else if (to.path.startsWith('/student') && auth.user?.role !== 'student') {
      next({ name: auth.user?.role === 'admin' ? 'adminDashboard' : 'teacherDashboard' })
    } else {
      next()
    }
  }
})

export default router




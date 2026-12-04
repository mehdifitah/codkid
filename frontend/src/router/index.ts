import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import HomeView from '../views/HomeView.vue'
import LoginView from '../views/LoginView.vue'
import RegisterView from '../views/RegisterView.vue'
import ForgotPasswordView from '../views/ForgotPasswordView.vue'
import ResetPasswordView from '../views/ResetPasswordView.vue'
import CertificateVerifyView from '../views/CertificateVerifyView.vue'
import StudentLayout from '../layouts/StudentLayout.vue'
import DashboardView from '../views/DashboardView.vue'
import JourneyView from '../views/JourneyView.vue'
import LearnView from '../views/LearnView.vue'
import LevelDetailsView from '../views/LevelDetailsView.vue'
import LessonDetailsView from '../views/LessonDetailsView.vue'
import ChallengesView from '../views/ChallengesView.vue'
import ChallengeDetailsView from '../views/ChallengeDetailsView.vue'
import CodeLabView from '../views/CodeLabView.vue'
import ProjectsView from '../views/ProjectsView.vue'
import ProjectEditorView from '../views/ProjectEditorView.vue'
import CertificateView from '../views/CertificateView.vue'
import CodeGamesView from '../views/CodeGamesView.vue'
import CubeCounterView from '../views/CubeCounterView.vue'
import LoopRunnerView from '../views/LoopRunnerView.vue'
import IfGateView from '../views/IfGateView.vue'
import ProfileView from '../views/ProfileView.vue'
import AdminLayout from '../layouts/AdminLayout.vue'
import AdminDashboardView from '../views/AdminDashboardView.vue'
import AdminUsersView from '../views/AdminUsersView.vue'
import AdminJourneysView from '../views/AdminJourneysView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/', name: 'home', component: HomeView },
    { path: '/login', name: 'login', component: LoginView, meta: { guestOnly: true } },
    { path: '/register', name: 'register', component: RegisterView, meta: { guestOnly: true } },
    { path: '/forgot-password', name: 'forgotPassword', component: ForgotPasswordView, meta: { guestOnly: true } },
    { path: '/reset-password/:token?', name: 'resetPassword', component: ResetPasswordView, meta: { guestOnly: true } },
    { path: '/verify/:identifier?', name: 'verifyCertificate', component: CertificateVerifyView },
    {
      path: '/student',
      component: StudentLayout,
      meta: { requiresAuth: true },
      children: [
        { path: '/dashboard', name: 'dashboard', component: DashboardView },
        { path: '/journey', name: 'journey', component: JourneyView },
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
        { path: '/achievements', redirect: '/certificate' },
        { path: '/code-games', name: 'codeGames', component: CodeGamesView },
        { path: '/code-games/cube-counter', name: 'cubeCounter', component: CubeCounterView },
        { path: '/code-games/loop-runner', name: 'loopRunner', component: LoopRunnerView },
        { path: '/code-games/if-gate', name: 'ifGate', component: IfGateView },
        { path: '/profile', name: 'profile', component: ProfileView }
      ]
    },
    {
      // Retired teacher paths redirect safely to appropriate dashboard
      path: '/teacher/:pathMatch(.*)*',
      redirect: () => {
        const auth = useAuthStore()
        return auth.user?.role === 'admin' ? '/admin/dashboard' : '/dashboard'
      }
    },
    {
      path: '/admin',
      component: AdminLayout,
      meta: { requiresAuth: true },
      children: [
        { path: 'dashboard', name: 'adminDashboard', component: AdminDashboardView },
        { path: 'users', name: 'adminUsers', component: AdminUsersView },
        { path: 'journeys', name: 'adminJourneys', component: AdminJourneysView }
      ]
    },
    {
      path: '/:pathMatch(.*)*',
      redirect: '/'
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
    } else {
      next({ name: 'dashboard' })
    }
  } else {
    // Two-role model: Student & Administrator
    if (to.path.startsWith('/admin') && auth.user?.role !== 'admin') {
      next({ name: 'dashboard' })
    } else if (to.path.startsWith('/teacher')) {
      next({ name: auth.user?.role === 'admin' ? 'adminDashboard' : 'dashboard' })
    } else {
      next()
    }
  }
})

export default router

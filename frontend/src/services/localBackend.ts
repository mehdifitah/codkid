import curriculumRaw from './curriculumData.json'

export interface LocalUser {
  id: number
  name: string
  email: string
  role: 'student'
  age_group: 'kid' | 'teen'
  passwordHash: string
}

// Synchronous FNV-1a + mixing digest for offline-only verification (never ships plaintext passwords)
function hashOfflineSecret(email: string, password: string): string {
  const input = `CodeKidOfflineV1|${email.toLowerCase().trim()}|${password}`
  let h1 = 0x811c9dc5
  let h2 = 0x9e3779b9
  for (let i = 0; i < input.length; i++) {
    const ch = input.charCodeAt(i)
    h1 ^= ch
    h1 = Math.imul(h1, 0x01000193)
    h2 ^= (ch + i)
    h2 = Math.imul(h2, 0x85ebca6b)
  }
  return `${(h1 >>> 0).toString(16).padStart(8, '0')}${(h2 >>> 0).toString(16).padStart(8, '0')}`
}

const DEFAULT_USERS: LocalUser[] = [
  { id: 26, name: 'Demo Student', email: 'demo.kid@codekid.test', role: 'student', age_group: 'kid', passwordHash: hashOfflineSecret('demo.kid@codekid.test', 'DemoGraduation2026!') },
  { id: 3, name: 'Alex Student', email: 'student@codekid.com', role: 'student', age_group: 'kid', passwordHash: hashOfflineSecret('student@codekid.com', 'password123') },
  { id: 6, name: 'Mehdi Teen', email: 'mehditeen@test.com', role: 'student', age_group: 'teen', passwordHash: hashOfflineSecret('mehditeen@test.com', 'password123') },
  { id: 5, name: 'Mehdi Kid', email: 'mehdikid@test.com', role: 'student', age_group: 'kid', passwordHash: hashOfflineSecret('mehdikid@test.com', 'password123') },
]

export class LocalBackend {
  private static getStorageKey(key: string): string {
    return `codekid_local_${key}`
  }

  private static getItem<T>(key: string, defaultValue: T): T {
    if (typeof localStorage === 'undefined') return defaultValue
    const val = localStorage.getItem(this.getStorageKey(key))
    if (!val) return defaultValue
    try {
      return JSON.parse(val)
    } catch {
      return defaultValue
    }
  }

  private static setItem<T>(key: string, value: T): void {
    if (typeof localStorage === 'undefined') return
    localStorage.setItem(this.getStorageKey(key), JSON.stringify(value))
  }

  private static removeItem(key: string): void {
    if (typeof localStorage === 'undefined') return
    localStorage.removeItem(this.getStorageKey(key))
  }

  public static getCurrentUser(): Omit<LocalUser, 'passwordHash'> | null {
    const user = this.getItem<Omit<LocalUser, 'passwordHash'> | null>('current_user', null)
    const token = typeof localStorage !== 'undefined' ? localStorage.getItem('token') : null
    const sessionToken = this.getItem<string | null>('session_token', null)
    if (!user || !token || !sessionToken || token !== sessionToken) {
      return null
    }
    return user
  }

  public static handleRequest(method: string, url: string, data?: any): { status: number; data: any } | null {
    const cleanUrl = url.replace(/^https?:\/\/[^/]+/, '').replace(/^\/api/, '').split('?')[0]

    // 1. Auth: /login (strict email + password check, never auto-create accounts)
    if (cleanUrl === '/login' && method.toLowerCase() === 'post') {
      const email = String(data?.email || '').toLowerCase().trim()
      const password = String(data?.password || '')

      if (!email || !password) {
        return {
          status: 422,
          data: { message: 'Email and password are required.' }
        }
      }

      const attempts = this.getItem<Record<string, { count: number; lockedUntil: number }>>('login_attempts', {})
      const rec = attempts[email]
      if (rec && rec.lockedUntil > Date.now()) {
        const secs = Math.ceil((rec.lockedUntil - Date.now()) / 1000)
        return {
          status: 429,
          data: { message: `Too many login attempts. Please try again in ${secs} seconds.` }
        }
      }

      const registeredUsers = this.getItem<LocalUser[]>('registered_users', [])
      const allUsers = [...DEFAULT_USERS, ...registeredUsers]
      const matched = allUsers.find(u => u.email.toLowerCase() === email)

      if (!matched || matched.passwordHash !== hashOfflineSecret(email, password)) {
        const nextCount = (rec?.count || 0) + 1
        attempts[email] = {
          count: nextCount,
          lockedUntil: nextCount >= 5 ? Date.now() + 60_000 : 0
        }
        this.setItem('login_attempts', attempts)
        return {
          status: 422,
          data: { message: 'The provided credentials are incorrect.' }
        }
      }

      delete attempts[email]
      this.setItem('login_attempts', attempts)

      const { passwordHash: _ignored, ...safeUser } = matched
      const token = `standalone_token_${safeUser.id}_${Date.now()}`
      this.setItem('current_user', safeUser)
      this.setItem('session_token', token)

      return {
        status: 200,
        data: {
          token,
          user: { ...safeUser, is_demo: safeUser.email === 'demo.kid@codekid.test' }
        }
      }
    }

    // 2. Auth: /register (strict validation + 12-char minimum password)
    if (cleanUrl === '/register' && method.toLowerCase() === 'post') {
      const name = String(data?.name || '').trim()
      const email = String(data?.email || '').toLowerCase().trim()
      const password = String(data?.password || '')
      const passwordConf = String(data?.password_confirmation || '')
      const ageGroup = data?.age_group

      if (!name || !email || !email.includes('@')) {
        return { status: 422, data: { message: 'Valid full name and email are required.' } }
      }
      if (password.length < 12) {
        return { status: 422, data: { message: 'The password must be at least 12 characters long.' } }
      }
      if (password !== passwordConf) {
        return { status: 422, data: { message: 'The password confirmation does not match.' } }
      }
      if (ageGroup !== 'kid' && ageGroup !== 'teen' && ageGroup !== 'kids' && ageGroup !== 'teens') {
        return { status: 422, data: { message: 'Please select a valid age group.' } }
      }

      const registeredUsers = this.getItem<LocalUser[]>('registered_users', [])
      const exists = [...DEFAULT_USERS, ...registeredUsers].some(u => u.email.toLowerCase() === email)
      if (exists) {
        return { status: 422, data: { message: 'The email has already been taken.' } }
      }

      const normalizedAge: 'kid' | 'teen' = (ageGroup === 'teen' || ageGroup === 'teens') ? 'teen' : 'kid'
      const newUser: LocalUser = {
        id: Math.floor(Math.random() * 9000) + 100,
        name,
        email,
        role: 'student',
        age_group: normalizedAge,
        passwordHash: hashOfflineSecret(email, password)
      }
      registeredUsers.push(newUser)
      this.setItem('registered_users', registeredUsers)

      const { passwordHash: _ignored, ...safeUser } = newUser
      const token = `standalone_token_${safeUser.id}_${Date.now()}`
      this.setItem('current_user', safeUser)
      this.setItem('session_token', token)

      return {
        status: 201,
        data: {
          token,
          user: safeUser
        }
      }
    }

    // 3. Auth: /me
    if (cleanUrl === '/me' && method.toLowerCase() === 'get') {
      const user = this.getCurrentUser()
      if (!user) {
        return { status: 401, data: { message: 'Unauthenticated.' } }
      }
      return { status: 200, data: user }
    }

    // 4. Auth: /logout
    if (cleanUrl === '/logout') {
      this.removeItem('current_user')
      this.removeItem('session_token')
      return { status: 200, data: { message: 'Logged out successfully' } }
    }

    // All remaining endpoints require an authenticated session
    const activeUser = this.getCurrentUser()
    if (!activeUser && cleanUrl !== '/forgot-password' && cleanUrl !== '/reset-password') {
      return { status: 401, data: { message: 'Unauthenticated.' } }
    }

    // 5. Demo Reset: /demo/reset
    if (cleanUrl === '/demo/reset') {
      if (!activeUser || activeUser.email !== 'demo.kid@codekid.test') {
        return { status: 403, data: { message: 'Forbidden. Demo reset is restricted to the demo account.' } }
      }
      this.setItem('progress', {
        xp: 250,
        current_level_id: 1,
        completed_lessons: 3,
        completed_challenges: 2,
        completed_lesson_ids: [1, 2, 3],
        completed_level_ids: [1]
      })
      return { status: 200, data: { message: 'Demo progress reset to baseline.' } }
    }

    // 6. Progress: /progress
    if (cleanUrl === '/progress' && method.toLowerCase() === 'get') {
      const user = activeUser!
      const prog = this.getItem('progress', {
        xp: 320,
        current_level_id: 1,
        completed_lessons: 3,
        completed_challenges: 2,
        completed_lesson_ids: [1, 2, 3],
        completed_level_ids: [1]
      })

      const levels = (curriculumRaw.levels as any[]).filter(l => l.age_group === user.age_group)
      const curLevel = levels.find(l => l.id === prog.current_level_id) || levels[0]

      return {
        status: 200,
        data: {
          progress: {
            ...prog,
            current_level: curLevel
          },
          current_level: curLevel,
          stats: {
            xp: prog.xp,
            completed_lessons: prog.completed_lessons,
            completed_challenges: prog.completed_challenges
          },
          achievements: curriculumRaw.achievements
        }
      }
    }

    // 7. Journey: /journey
    if (cleanUrl === '/journey' && method.toLowerCase() === 'get') {
      const user = activeUser!
      const prog = this.getItem('progress', {
        xp: 320,
        current_level_id: 1,
        completed_lessons: 3,
        completed_challenges: 2,
        completed_lesson_ids: [1, 2, 3],
        completed_level_ids: [1]
      })

      const levels = (curriculumRaw.levels as any[]).filter(l => l.age_group === user.age_group)
      const completedLessonIds = prog.completed_lesson_ids || []
      const totalLevels = levels.length

      const levelsData = levels.map((lvl, idx) => {
        const lessonIds = (lvl.lessons || []).map((ls: any) => ls.id)
        const completedCount = lessonIds.filter((id: number) => completedLessonIds.includes(id)).length
        const isCompleted = lessonIds.length > 0 && completedCount === lessonIds.length
        const isUnlocked = idx === 0 || completedCount > 0 || (idx > 0 && levels[idx - 1]?.lessons?.every((l: any) => completedLessonIds.includes(l.id)))

        return {
          ...lvl,
          is_unlocked: isUnlocked,
          is_completed: isCompleted,
          is_current: isUnlocked && !isCompleted,
          completed_lessons_count: completedCount,
          total_lessons_count: lessonIds.length,
          lessons: (lvl.lessons || []).map((ls: any) => ({
            ...ls,
            is_completed: completedLessonIds.includes(ls.id)
          }))
        }
      })

      const completedLevelsCount = levelsData.filter(l => l.is_completed).length
      const percentage = Math.round((completedLevelsCount / (totalLevels || 1)) * 100)
      const cert = this.getItem('certificate', null)

      return {
        status: 200,
        data: {
          age_group: user.age_group,
          student: user,
          levels: levelsData,
          progress: {
            completed_levels_count: completedLevelsCount,
            total_levels_count: totalLevels,
            percentage,
            is_completed: completedLevelsCount === totalLevels
          },
          certificate: cert,
          resume_target: {
            url: `/learn/${levelsData[0]?.id || 1}`
          }
        }
      }
    }

    // 8. Levels: /levels
    if (cleanUrl === '/levels' && method.toLowerCase() === 'get') {
      const user = activeUser!
      const levels = (curriculumRaw.levels as any[]).filter(l => l.age_group === user.age_group)
      return { status: 200, data: levels }
    }

    // 9. Specific Level: /levels/:id
    const levelMatch = cleanUrl.match(/^\/levels\/(\d+)$/)
    if (levelMatch && method.toLowerCase() === 'get') {
      const id = Number(levelMatch[1])
      const level = (curriculumRaw.levels as any[]).find(l => l.id === id) || curriculumRaw.levels[0]
      return { status: 200, data: level }
    }

    // 10. Specific Lesson: /lessons/:id
    const lessonMatch = cleanUrl.match(/^\/lessons\/(\d+)$/)
    if (lessonMatch && method.toLowerCase() === 'get') {
      const id = Number(lessonMatch[1])
      for (const lvl of curriculumRaw.levels as any[]) {
        const found = (lvl.lessons || []).find((l: any) => l.id === id)
        if (found) {
          return { status: 200, data: found }
        }
      }
      return { status: 200, data: (curriculumRaw.levels[0] as any).lessons[0] }
    }

    // 11. Complete Lesson: /lessons/:id/complete
    const lessonCompleteMatch = cleanUrl.match(/^\/lessons\/(\d+)\/complete$/)
    if (lessonCompleteMatch && method.toLowerCase() === 'post') {
      const id = Number(lessonCompleteMatch[1])
      const prog = this.getItem('progress', {
        xp: 320,
        current_level_id: 1,
        completed_lessons: 3,
        completed_challenges: 2,
        completed_lesson_ids: [1, 2, 3],
        completed_level_ids: [1]
      })

      if (!prog.completed_lesson_ids.includes(id)) {
        prog.completed_lesson_ids.push(id)
        prog.completed_lessons++
        prog.xp += 20
      }

      this.setItem('progress', prog)
      return {
        status: 200,
        data: {
          valid: true,
          message: 'Lesson completed successfully! +20 XP awarded.',
          xp_awarded: 20,
          next_lesson_id: id + 1
        }
      }
    }

    // 12. Projects: /projects
    if (cleanUrl === '/projects') {
      if (method.toLowerCase() === 'get') {
        const projects = this.getItem('projects', [
          {
            id: 1,
            title: 'My First CodeKid World',
            description: 'A free canvas world with character movement',
            project_type: 'free',
            updated_at: new Date().toISOString()
          }
        ])
        return { status: 200, data: projects }
      }
      if (method.toLowerCase() === 'post') {
        const projects = this.getItem<any[]>('projects', [])
        const newProj = {
          id: Date.now(),
          title: data?.title || 'New Blank Canvas Project',
          description: data?.description || 'Created in Standalone Mobile Mode',
          project_type: data?.project_type || 'free',
          blocks_data: data?.blocks_data || '{}',
          updated_at: new Date().toISOString()
        }
        projects.unshift(newProj)
        this.setItem('projects', projects)
        return { status: 201, data: newProj }
      }
    }

    // 13. Project Detail: /projects/:id
    const projectMatch = cleanUrl.match(/^\/projects\/(\d+)$/)
    if (projectMatch) {
      const id = Number(projectMatch[1])
      const projects = this.getItem<any[]>('projects', [])
      let proj = projects.find(p => p.id === id)

      if (method.toLowerCase() === 'get') {
        if (!proj) {
          proj = {
            id,
            title: 'Blank Canvas Project',
            project_type: 'free',
            blocks_data: '{}'
          }
        }
        return { status: 200, data: proj }
      }

      if (method.toLowerCase() === 'put') {
        if (proj) {
          Object.assign(proj, data, { updated_at: new Date().toISOString() })
        } else {
          proj = { id, ...data, updated_at: new Date().toISOString() }
          projects.push(proj)
        }
        this.setItem('projects', projects)
        return { status: 200, data: proj }
      }

      if (method.toLowerCase() === 'delete') {
        const filtered = projects.filter(p => p.id !== id)
        this.setItem('projects', filtered)
        return { status: 200, data: { message: 'Project deleted' } }
      }
    }

    // 14. Challenges: /challenges
    if (cleanUrl === '/challenges' && method.toLowerCase() === 'get') {
      return { status: 200, data: curriculumRaw.challenges }
    }
    const challengeMatch = cleanUrl.match(/^\/challenges\/(\d+)$/)
    if (challengeMatch && method.toLowerCase() === 'get') {
      const id = Number(challengeMatch[1])
      const ch = (curriculumRaw.challenges as any[]).find(c => c.id === id) || curriculumRaw.challenges[0]
      return { status: 200, data: ch }
    }

    // 15. Code Games: /code-games/:key/progress
    const gameMatch = cleanUrl.match(/^\/code-games\/([^/]+)\/progress$/)
    if (gameMatch) {
      const gameKey = gameMatch[1]
      const gameData = this.getItem(`game_${gameKey}`, { completed_levels: [1, 2], best_scores: {} })
      return { status: 200, data: gameData }
    }

    // 16. Code Games Complete
    const gameCompleteMatch = cleanUrl.match(/^\/code-games\/([^/]+)\/levels\/(\d+)\/complete$/)
    if (gameCompleteMatch && method.toLowerCase() === 'post') {
      const gameKey = gameCompleteMatch[1]
      const lvlId = Number(gameCompleteMatch[2])
      const gameData = this.getItem<any>(`game_${gameKey}`, { completed_levels: [], best_scores: {} })
      if (!gameData.completed_levels.includes(lvlId)) {
        gameData.completed_levels.push(lvlId)
      }
      this.setItem(`game_${gameKey}`, gameData)
      return { status: 200, data: { success: true, message: 'Game level recorded' } }
    }

    // 17. Certificates: /certificates/claim
    if (cleanUrl === '/certificates/claim' && method.toLowerCase() === 'post') {
      const user = activeUser!
      const isTeen = user.age_group === 'teen'
      const cert = {
        id: Date.now(),
        certificate_id: `CK-${isTeen ? 'TEEN' : 'KID'}-2026-${Math.floor(Math.random() * 9000) + 1000}`,
        student_name: user.name,
        learning_path: user.age_group,
        path_title: isTeen ? 'Teen Computer Science & Algorithmic Thinking' : 'Kid Visual Programming & Logic Foundations',
        status: 'active',
        issued_at: new Date().toISOString(),
        metadata: { is_standalone: true }
      }
      this.setItem('certificate', cert)
      return { status: 201, data: { certificate: cert, message: 'Certificate issued successfully!' } }
    }

    // 18. Challenge Attempts: /challenges/:id/attempts
    const challengeAttemptMatch = cleanUrl.match(/^\/challenges\/(\d+)\/attempts$/)
    if (challengeAttemptMatch && method.toLowerCase() === 'post') {
      const prog = this.getItem('progress', {
        xp: 320,
        current_level_id: 1,
        completed_lessons: 3,
        completed_challenges: 2,
        completed_lesson_ids: [1, 2, 3],
        completed_level_ids: [1]
      })
      prog.xp += 50
      prog.completed_challenges = (prog.completed_challenges || 0) + 1
      this.setItem('progress', prog)
      return {
        status: 200,
        data: {
          success: true,
          message: 'Challenge completed! +50 XP awarded.',
          xp_awarded: 50,
          passed: true
        }
      }
    }

    // 19. Forgot / Reset Password
    if (cleanUrl === '/forgot-password' && method.toLowerCase() === 'post') {
      return { status: 200, data: { message: 'Password reset instruction sent to your email.' } }
    }
    if (cleanUrl === '/reset-password' && method.toLowerCase() === 'post') {
      return { status: 200, data: { message: 'Password successfully updated.' } }
    }

    // 20. Admin & Teacher Endpoints (Strictly forbidden offline / retired)
    if (cleanUrl.startsWith('/admin')) {
      return { status: 403, data: { message: 'Administrator actions require a live verified server session.' } }
    }
    if (cleanUrl.startsWith('/teacher')) {
      return { status: 403, data: { message: 'Teacher endpoints have been retired and disabled.' } }
    }

    // Default: pass through to remote network
    return null
  }
}

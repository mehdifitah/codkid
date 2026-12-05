import curriculumRaw from './curriculumData.json'
import { ExecutionEngine } from '../coding-engine/ExecutionEngine'
import type { Command, World } from '../coding-engine/types'

const MISSION_OBSTACLES: Record<number, Array<{ x: number; y: number }>> = {
  1: [{ x: 0, y: 1 }, { x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 4, y: 1 }],
  2: [{ x: 0, y: 1 }, { x: 1, y: 2 }, { x: 3, y: 0 }, { x: 3, y: 1 }],
  3: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 2, y: 2 }],
  4: [{ x: 1, y: 0 }, { x: 2, y: 1 }, { x: 1, y: 2 }, { x: 3, y: 2 }],
  5: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 4, y: 1 }, { x: 5, y: 1 }],
  6: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 1, y: 2 }, { x: 2, y: 2 }, { x: 3, y: 3 }],
  7: [{ x: 2, y: 1 }, { x: 3, y: 1 }, { x: 4, y: 1 }, { x: 1, y: 3 }, { x: 2, y: 3 }],
  8: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 2 }, { x: 1, y: 3 }],
  9: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 2, y: 3 }, { x: 3, y: 3 }, { x: 4, y: 2 }],
  10: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 4, y: 1 }, { x: 5, y: 1 }, { x: 6, y: 1 }],
  11: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 4, y: 1 }, { x: 2, y: 3 }, { x: 3, y: 3 }, { x: 4, y: 3 }, { x: 5, y: 3 }, { x: 1, y: 4 }],
  12: [{ x: 1, y: 1 }, { x: 2, y: 1 }, { x: 3, y: 1 }, { x: 5, y: 1 }, { x: 2, y: 3 }, { x: 3, y: 3 }, { x: 4, y: 3 }, { x: 5, y: 3 }, { x: 6, y: 3 }, { x: 1, y: 4 }],
}

function countNestedCommands(commands: any[]): number {
  let count = 0
  for (const cmd of commands) {
    if (!cmd || typeof cmd !== 'object') continue
    count++
    if (Array.isArray(cmd.body) && cmd.body.length > 0) {
      count += countNestedCommands(cmd.body)
    }
    if (Array.isArray(cmd.elseBody) && cmd.elseBody.length > 0) {
      count += countNestedCommands(cmd.elseBody)
    }
  }
  return Math.max(1, count)
}

function buildAuthoritativeChallengeWorld(challenge: any): World {
  let init: any = {}
  let goal: any = {}
  try {
    init = typeof challenge.initial_world === 'string' ? JSON.parse(challenge.initial_world) : (challenge.initial_world || {})
  } catch { init = {} }
  try {
    goal = typeof challenge.goal === 'string' ? JSON.parse(challenge.goal) : (challenge.goal || {})
  } catch { goal = {} }

  const startX = Number(init.x ?? 0)
  const startY = Number(init.y ?? 0)
  const startDir = String(init.dir ?? init.playerStartDirection ?? 'EAST').toUpperCase() as World['playerStartDirection']
  const targetX = Number(goal.x ?? 3)
  const targetY = Number(goal.y ?? 0)

  const width = Math.max(Number(init.width ?? 6), startX + 2, targetX + 1)
  const height = Math.max(Number(init.height ?? 5), startY + 2, targetY + 1)

  const rawObstacles: Array<{ x: number; y: number }> = Array.isArray(init.obstacles)
    ? init.obstacles
    : (MISSION_OBSTACLES[Number(challenge.id)] || [])

  const obstacles = rawObstacles.filter((o) => {
    const ox = Number(o?.x ?? -1)
    const oy = Number(o?.y ?? -1)
    return ox >= 0 && ox < width && oy >= 0 && oy < height &&
      !(ox === startX && oy === startY) &&
      !(ox === targetX && oy === targetY)
  })

  return {
    width,
    height,
    playerStart: { x: startX, y: startY },
    playerStartDirection: startDir,
    target: { x: targetX, y: targetY },
    obstacles,
    collectibles: []
  }
}

function simulateWorldCommands(world: World, commands: Command[]): { success: boolean; error?: string } {
  const safeWorld: World = JSON.parse(JSON.stringify({
    width: world.width ?? 6,
    height: world.height ?? 5,
    playerStart: world.playerStart ?? { x: 0, y: 0 },
    playerStartDirection: world.playerStartDirection ?? 'EAST',
    target: world.target ?? { x: -1, y: -1 },
    obstacles: Array.isArray(world.obstacles) ? world.obstacles : [],
    collectibles: Array.isArray(world.collectibles) ? world.collectibles : []
  }))
  const engine = new ExecutionEngine(safeWorld)
  engine.loadProgram(commands)

  let guard = 0
  while (
    engine.currentState.status !== 'SUCCESS' &&
    engine.currentState.status !== 'ERROR' &&
    engine.currentState.status !== 'FAILED' &&
    guard < engine.maxSteps + 10
  ) {
    const res = engine.step()
    guard++
    if (!res && engine.currentState.status !== 'RUNNING') break
  }

  if (engine.currentState.status === 'SUCCESS') {
    return { success: true }
  }
  return {
    success: false,
    error: engine.currentState.errorMessage || engine.currentState.friendlyError || 'Program finished without reaching the goal.'
  }
}

function simulateCubeCounter(levelId: number, commands: any[]): { success: boolean; command_count?: number; error?: string } {
  const levels: Record<number, { startX: number; targetX: number; minX: number; maxX: number }> = {
    1: { startX: 0, targetX: 1, minX: -2, maxX: 5 },
    2: { startX: 0, targetX: 3, minX: -2, maxX: 5 },
    3: { startX: 3, targetX: 1, minX: -2, maxX: 5 },
    4: { startX: 1, targetX: 4, minX: -2, maxX: 5 },
    5: { startX: 2, targetX: 0, minX: -2, maxX: 5 },
  }
  const lvl = levels[levelId]
  if (!lvl) return { success: false, error: 'Invalid Cube Counter level.' }

  let x = lvl.startX
  let count = 0
  for (const cmd of commands) {
    if (!cmd || typeof cmd !== 'object') continue
    const type = String(cmd.type || '').toUpperCase()
    count++
    if (count > 100) return { success: false, error: 'Too many commands submitted.' }
    if (type === 'INCREMENT') x++
    else if (type === 'DECREMENT') x--
    else return { success: false, error: `Unsupported Cube Counter command '${type}'.` }
    if (x < lvl.minX || x > lvl.maxX) return { success: false, error: `Cube moved out of bounds at x=${x}.` }
  }
  if (x !== lvl.targetX) {
    return { success: false, error: `Cube finished at x=${x}, expected target x=${lvl.targetX}.` }
  }
  return { success: true, command_count: Math.max(1, count) }
}

function simulateLoopRunner(levelId: number, commands: any[]): { success: boolean; command_count?: number; error?: string } {
  const levels: Record<number, { w: number; h: number; sx: number; sy: number; dir: string; tx: number; ty: number; items: number[][]; req: number; max: number | null }> = {
    1: { w: 5, h: 1, sx: 0, sy: 0, dir: 'RIGHT', tx: 3, ty: 0, items: [[3, 0]], req: 1, max: 2 },
    2: { w: 6, h: 1, sx: 0, sy: 0, dir: 'RIGHT', tx: 5, ty: 0, items: [[1, 0], [3, 0], [5, 0]], req: 3, max: null },
    3: { w: 4, h: 4, sx: 0, sy: 0, dir: 'RIGHT', tx: 3, ty: 3, items: [[3, 0], [3, 3]], req: 2, max: null },
    4: { w: 5, h: 5, sx: 0, sy: 0, dir: 'RIGHT', tx: 0, ty: 0, items: [[4, 0], [4, 4], [0, 4]], req: 3, max: null },
    5: { w: 6, h: 6, sx: 1, sy: 1, dir: 'RIGHT', tx: 1, ty: 1, items: [[4, 1], [4, 4], [1, 4]], req: 3, max: 4 },
  }
  const lvl = levels[levelId]
  if (!lvl) return { success: false, error: 'Invalid Loop Runner level.' }

  const cmdCount = countNestedCommands(commands)
  if (lvl.max !== null && cmdCount > lvl.max) {
    return { success: false, error: `Used ${cmdCount} commands, exceeding limit of ${lvl.max}.` }
  }

  let x = lvl.sx
  let y = lvl.sy
  const dirs = ['UP', 'RIGHT', 'DOWN', 'LEFT']
  let dirIdx = dirs.indexOf(lvl.dir)
  const collected = new Set<string>()
  let steps = 0
  let err: string | null = null

  const exec = (list: any[]) => {
    for (const cmd of list) {
      if (err !== null || !cmd || typeof cmd !== 'object') return
      const type = String(cmd.type || '').toUpperCase()
      if (type === 'REPEAT') {
        const times = Number(cmd.times ?? 0)
        if (!Number.isFinite(times) || times < 0 || times > 50) {
          err = 'Invalid repeat count.'
          return
        }
        const body = Array.isArray(cmd.body) ? cmd.body : []
        for (let i = 0; i < times; i++) {
          exec(body)
          if (err !== null) return
        }
        continue
      }

      steps++
      if (steps > 300) {
        err = 'Execution exceeded maximum step limit.'
        return
      }

      if (type === 'TURN_LEFT') dirIdx = (dirIdx + 3) % 4
      else if (type === 'TURN_RIGHT') dirIdx = (dirIdx + 1) % 4
      else if (type === 'MOVE') {
        const d = dirs[dirIdx]
        const nx = x + (d === 'RIGHT' ? 1 : (d === 'LEFT' ? -1 : 0))
        const ny = y + (d === 'DOWN' ? 1 : (d === 'UP' ? -1 : 0))
        if (nx < 0 || nx >= lvl.w || ny < 0 || ny >= lvl.h) {
          err = `Moved out of bounds at (${nx}, ${ny}).`
          return
        }
        x = nx
        y = ny
        for (const item of lvl.items) {
          if (item[0] === x && item[1] === y) collected.add(`${x},${y}`)
        }
      } else {
        err = `Unsupported Loop Runner command '${type}'.`
        return
      }
    }
  }

  exec(commands)
  if (err !== null) return { success: false, error: err }
  if (collected.size < lvl.req) return { success: false, error: 'Not all required items were collected.' }
  if (x !== lvl.tx || y !== lvl.ty) return { success: false, error: `Runner stopped at (${x}, ${y}), expected (${lvl.tx}, ${lvl.ty}).` }
  return { success: true, command_count: cmdCount }
}

function simulateIfGate(levelId: number, commands: any[]): { success: boolean; command_count?: number; error?: string } {
  const levels: Record<number, { w: number; h: number; sx: number; sy: number; dir: string; tx: number; ty: number; gates: Array<[number, number, boolean]>; traps: number[][]; max: number | null }> = {
    1: { w: 3, h: 1, sx: 0, sy: 0, dir: 'RIGHT', tx: 2, ty: 0, gates: [], traps: [], max: 3 },
    2: { w: 4, h: 1, sx: 0, sy: 0, dir: 'RIGHT', tx: 3, ty: 0, gates: [[1, 0, true]], traps: [], max: null },
    3: { w: 3, h: 3, sx: 0, sy: 0, dir: 'RIGHT', tx: 0, ty: 2, gates: [], traps: [[2, 0]], max: null },
    4: { w: 4, h: 4, sx: 0, sy: 0, dir: 'RIGHT', tx: 3, ty: 3, gates: [[2, 0, false]], traps: [[1, 3]], max: null },
    5: { w: 5, h: 5, sx: 0, sy: 0, dir: 'RIGHT', tx: 4, ty: 4, gates: [[2, 0, true], [0, 2, false]], traps: [[4, 0], [2, 2]], max: null },
  }
  const lvl = levels[levelId]
  if (!lvl) return { success: false, error: 'Invalid If Gate level.' }

  const cmdCount = countNestedCommands(commands)
  if (lvl.max !== null && cmdCount > lvl.max) {
    return { success: false, error: `Used ${cmdCount} commands, exceeding limit of ${lvl.max}.` }
  }

  let x = lvl.sx
  let y = lvl.sy
  const dirs = ['UP', 'RIGHT', 'DOWN', 'LEFT']
  let dirIdx = dirs.indexOf(lvl.dir)
  let steps = 0
  let err: string | null = null

  const nextOf = (cx: number, cy: number, dIdx: number): [number, number] => {
    const d = dirs[dIdx]
    return [
      cx + (d === 'RIGHT' ? 1 : (d === 'LEFT' ? -1 : 0)),
      cy + (d === 'DOWN' ? 1 : (d === 'UP' ? -1 : 0))
    ]
  }

  const execBasic = (type: string) => {
    steps++
    if (steps > 200) {
      err = 'Execution exceeded maximum step limit.'
      return
    }
    if (type === 'TURN_LEFT') dirIdx = (dirIdx + 3) % 4
    else if (type === 'TURN_RIGHT') dirIdx = (dirIdx + 1) % 4
    else if (type === 'MOVE') {
      const [nx, ny] = nextOf(x, y, dirIdx)
      if (nx < 0 || nx >= lvl.w || ny < 0 || ny >= lvl.h) {
        err = `Moved out of bounds at (${nx}, ${ny}).`
        return
      }
      x = nx
      y = ny
      if (lvl.traps.some(t => t[0] === x && t[1] === y)) {
        err = `Triggered a trap at (${x}, ${y}).`
        return
      }
      if (lvl.gates.some(g => g[0] === x && g[1] === y && !g[2])) {
        err = `Hit a closed gate at (${x}, ${y}).`
        return
      }
    } else {
      err = `Unsupported If Gate command '${type}'.`
    }
  }

  for (const cmd of commands) {
    if (err !== null || !cmd || typeof cmd !== 'object') break
    const type = String(cmd.type || '').toUpperCase()
    if (type === 'IF_CLEAR' || type === 'IF_GATE_OPEN') {
      const [nx, ny] = nextOf(x, y, dirIdx)
      const inBounds = nx >= 0 && nx < lvl.w && ny >= 0 && ny < lvl.h
      let cond = false
      if (type === 'IF_CLEAR') {
        const isTrap = lvl.traps.some(t => t[0] === nx && t[1] === ny)
        const isClosedGate = lvl.gates.some(g => g[0] === nx && g[1] === ny && !g[2])
        cond = inBounds && !isTrap && !isClosedGate
      } else {
        cond = lvl.gates.some(g => g[0] === nx && g[1] === ny && g[2])
      }
      if (cond && Array.isArray(cmd.body)) {
        for (const child of cmd.body) {
          if (err !== null || !child || typeof child !== 'object') break
          execBasic(String(child.type || '').toUpperCase())
        }
      }
    } else {
      execBasic(type)
    }
  }

  if (err !== null) return { success: false, error: err }
  if (x !== lvl.tx || y !== lvl.ty) return { success: false, error: `Character stopped at (${x}, ${y}), expected (${lvl.tx}, ${lvl.ty}).` }
  return { success: true, command_count: cmdCount }
}

export interface LocalUser {
  id: number
  name: string
  email: string
  role: 'student' | 'admin'
  age_group: 'kid' | 'teen'
  passwordHash: string
  created_at?: string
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

const DEFAULT_CREATED_AT = '2026-10-11T12:00:00.000Z'

const DEFAULT_USERS: LocalUser[] = [
  // Verified Administrator (precomputed hash only — plaintext password is never bundled)
  { id: 31, name: 'Platform Administrator', email: 'admin.owner@codekid.com', role: 'admin', age_group: 'kid', passwordHash: 'bd34244ba58e4ec2', created_at: '2026-12-04T11:30:00.000Z' },
  // Demo Presentation Student (100% Completed)
  { id: 26, name: 'Demo Student', email: 'demo.kid@codekid.test', role: 'student', age_group: 'kid', passwordHash: hashOfflineSecret('demo.kid@codekid.test', 'DemoGraduation2026!'), created_at: DEFAULT_CREATED_AT },
  // Project Kid Track Students
  { id: 3, name: 'Alex Student', email: 'student@codekid.com', role: 'student', age_group: 'kid', passwordHash: hashOfflineSecret('student@codekid.com', 'password123'), created_at: DEFAULT_CREATED_AT },
  { id: 4, name: 'mehdi', email: 'mehdi111@test.com', role: 'student', age_group: 'kid', passwordHash: hashOfflineSecret('mehdi111@test.com', 'password123'), created_at: DEFAULT_CREATED_AT },
  { id: 5, name: 'Mehdi Kid', email: 'mehdikid@test.com', role: 'student', age_group: 'kid', passwordHash: hashOfflineSecret('mehdikid@test.com', 'password123'), created_at: DEFAULT_CREATED_AT },
  { id: 15, name: 'Leo Rossi', email: 'leo.rossi@codekid.com', role: 'student', age_group: 'kid', passwordHash: hashOfflineSecret('leo.rossi@codekid.com', 'password123'), created_at: DEFAULT_CREATED_AT },
  { id: 16, name: 'Maya Chen', email: 'maya.chen@codekid.com', role: 'student', age_group: 'kid', passwordHash: hashOfflineSecret('maya.chen@codekid.com', 'password123'), created_at: DEFAULT_CREATED_AT },
  { id: 17, name: 'Yasmine Benali', email: 'yasmine.benali@codekid.com', role: 'student', age_group: 'kid', passwordHash: hashOfflineSecret('yasmine.benali@codekid.com', 'password123'), created_at: DEFAULT_CREATED_AT },
  { id: 18, name: 'Adam Smith', email: 'adam.smith@codekid.com', role: 'student', age_group: 'kid', passwordHash: hashOfflineSecret('adam.smith@codekid.com', 'password123'), created_at: DEFAULT_CREATED_AT },
  // Project Teen Track Students
  { id: 6, name: 'Mehdi Teen', email: 'mehditeen@test.com', role: 'student', age_group: 'teen', passwordHash: hashOfflineSecret('mehditeen@test.com', 'password123'), created_at: DEFAULT_CREATED_AT },
  { id: 7, name: 'Mehdi Teen', email: 'mehditeen@gmail.com', role: 'student', age_group: 'teen', passwordHash: hashOfflineSecret('mehditeen@gmail.com', 'password123'), created_at: DEFAULT_CREATED_AT },
  { id: 19, name: 'Zack Taylor', email: 'zack.taylor@codekid.com', role: 'student', age_group: 'teen', passwordHash: hashOfflineSecret('zack.taylor@codekid.com', 'password123'), created_at: DEFAULT_CREATED_AT },
  { id: 20, name: 'Layla Mansoor', email: 'layla.mansoor@codekid.com', role: 'student', age_group: 'teen', passwordHash: hashOfflineSecret('layla.mansoor@codekid.com', 'password123'), created_at: DEFAULT_CREATED_AT },
  { id: 21, name: 'Marcus Vance', email: 'marcus.vance@codekid.com', role: 'student', age_group: 'teen', passwordHash: hashOfflineSecret('marcus.vance@codekid.com', 'password123'), created_at: DEFAULT_CREATED_AT },
  { id: 22, name: 'Amina Idrissi', email: 'amina.idrissi@codekid.com', role: 'student', age_group: 'teen', passwordHash: hashOfflineSecret('amina.idrissi@codekid.com', 'password123'), created_at: DEFAULT_CREATED_AT },
  { id: 23, name: 'David Kim', email: 'david.kim@codekid.com', role: 'student', age_group: 'teen', passwordHash: hashOfflineSecret('david.kim@codekid.com', 'password123'), created_at: DEFAULT_CREATED_AT },
]

const isDemoUser = (user: { email?: string; is_demo?: boolean } | null | undefined): boolean => {
  return Boolean(user && (user.is_demo || user.email?.toLowerCase() === 'demo.kid@codekid.test'))
}

const buildDemoProjects = () => {
  const now = new Date().toISOString()
  return [
    {
      id: 9001,
      title: 'Graduation Maze Adventure',
      description: 'Completed maze navigation game using loops and turns',
      project_type: 'maze',
      blocks_data: JSON.stringify({
        text_code: 'repeat(3) {\n  move();\n}\n',
        codingMode: 'text'
      }),
      updated_at: now
    },
    {
      id: 9002,
      title: 'Robo Space Odyssey Story',
      description: 'Completed interactive story with scenes and dialogue',
      project_type: 'story',
      blocks_data: JSON.stringify({
        text_code: 'changeScene("space");\nshow("robot");\nsay("robot", "Mission accomplished!");\n',
        codingMode: 'text'
      }),
      updated_at: now
    },
    {
      id: 9003,
      title: 'Geometric Star Drawing',
      description: 'Completed turtle drawing studio project',
      project_type: 'drawing',
      blocks_data: JSON.stringify({
        text_code: 'penDown();\nrepeat(4) {\n  move(80);\n  turnRight(90);\n}\npenUp();\n',
        codingMode: 'text'
      }),
      updated_at: now
    },
    {
      id: 9004,
      title: 'CodeKid Arcade Sandbox',
      description: 'Completed blank canvas world with hero movement and score',
      project_type: 'free',
      blocks_data: JSON.stringify({
        text_code: 'int score = 100;\nshowScore(score);\nprint("All CodeKid projects completed!");\n',
        codingMode: 'text'
      }),
      updated_at: now
    }
  ]
}

const buildDemoProgress = () => {
  const kidLevels = (curriculumRaw.levels as any[]).filter(l => l.age_group === 'kid')
  const allLevelIds = kidLevels.map(l => l.id)
  const allLessonIds = kidLevels.flatMap(l => (l.lessons || []).map((ls: any) => ls.id))
  const allChallengeIds = (curriculumRaw.challenges as any[]).map(c => c.id)
  const totalChallenges = allChallengeIds.length
  const completedAt = new Date().toISOString()

  return {
    xp: allLessonIds.length * 20 + totalChallenges * 50,
    current_level_id: allLevelIds[allLevelIds.length - 1] || 12,
    completed_lessons: allLessonIds.length,
    completed_challenges: totalChallenges,
    completed_lesson_ids: allLessonIds,
    completed_challenge_ids: allChallengeIds,
    completed_level_ids: allLevelIds,
    journey_completed: true,
    journey_completed_at: completedAt
  }
}

const buildDemoCertificate = (user: Omit<LocalUser, 'passwordHash'>) => ({
  id: 9901,
  certificate_id: 'DEMO-CK-KID-2026-0001',
  student_name: user.name,
  learning_path: 'kid',
  path_title: 'Kid Visual Programming & Logic Foundations [DEMO PRESENTATION]',
  status: 'active',
  issued_at: new Date().toISOString(),
  metadata: { is_demo: true, is_standalone: true }
})

const buildDefaultProgress = (user: Omit<LocalUser, 'passwordHash'>) => {
  if (isDemoUser(user)) {
    return buildDemoProgress()
  }
  const userLevels = (curriculumRaw.levels as any[]).filter(l => l.age_group === user.age_group)
  const firstLevel = userLevels[0]
  return {
    xp: 0,
    current_level_id: firstLevel?.id || 1,
    completed_lessons: 0,
    completed_challenges: 0,
    completed_lesson_ids: [] as number[],
    completed_challenge_ids: [] as number[],
    completed_level_ids: [] as number[],
    journey_completed: false,
    journey_completed_at: null as string | null
  }
}

export class LocalBackend {
  private static getStorageKey(key: string): string {
    return `codekid_local_${key}`
  }

  private static getUserKey(userId: number, key: string): string {
    return `u_${userId}_${key}`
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

  private static seedDemoData(user: Omit<LocalUser, 'passwordHash'>): void {
    this.setItem(this.getUserKey(user.id, 'progress'), buildDemoProgress())
    this.setItem(this.getUserKey(user.id, 'projects'), buildDemoProjects())
    this.setItem(this.getUserKey(user.id, 'certificate'), buildDemoCertificate(user))
    for (const gameKey of ['cube-counter', 'loop-runner', 'if-gate']) {
      this.setItem(this.getUserKey(user.id, `game_${gameKey}`), {
        completed_levels: [1, 2, 3, 4, 5],
        best_scores: { 1: 1, 2: 2, 3: 2, 4: 3, 5: 3 }
      })
    }
  }

  private static getUserProgress(user: Omit<LocalUser, 'passwordHash'>) {
    const key = this.getUserKey(user.id, 'progress')
    const existing = this.getItem<any>(key, null)
    if (existing) return existing
    const initial = buildDefaultProgress(user)
    this.setItem(key, initial)
    return initial
  }

  private static getUserProjects(user: Omit<LocalUser, 'passwordHash'>): any[] {
    const key = this.getUserKey(user.id, 'projects')
    const existing = this.getItem<any[] | null>(key, null)
    if (existing) return existing
    const initial = isDemoUser(user)
      ? buildDemoProjects()
      : [
          {
            id: 1,
            title: 'My First CodeKid World',
            description: 'A free canvas world with character movement',
            project_type: 'free',
            blocks_data: '{}',
            updated_at: new Date().toISOString()
          }
        ]
    this.setItem(key, initial)
    return initial
  }

  private static getUserCertificate(user: Omit<LocalUser, 'passwordHash'>) {
    const key = this.getUserKey(user.id, 'certificate')
    const existing = this.getItem<any>(key, null)
    if (existing) return existing
    if (isDemoUser(user)) {
      const cert = buildDemoCertificate(user)
      this.setItem(key, cert)
      return cert
    }
    return null
  }

  private static getUserGameData(user: Omit<LocalUser, 'passwordHash'>, gameKey: string) {
    const key = this.getUserKey(user.id, `game_${gameKey}`)
    const existing = this.getItem<any>(key, null)
    if (existing) return existing
    const initial = isDemoUser(user)
      ? { completed_levels: [1, 2, 3, 4, 5], best_scores: { 1: 1, 2: 2, 3: 2, 4: 3, 5: 3 } }
      : { completed_levels: [] as number[], best_scores: {} as Record<number, number> }
    this.setItem(key, initial)
    return initial
  }

  public static getCurrentUser(): (Omit<LocalUser, 'passwordHash'> & { is_demo?: boolean }) | null {
    const user = this.getItem<(Omit<LocalUser, 'passwordHash'> & { is_demo?: boolean }) | null>('current_user', null)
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

      const deletedIds = this.getItem<number[]>('deleted_user_ids', [])
      const overrides = this.getItem<Record<number, Partial<LocalUser>>>('user_overrides', {})
      const registeredUsers = this.getItem<LocalUser[]>('registered_users', [])
      const allUsers = [...DEFAULT_USERS, ...registeredUsers]
        .filter(u => !deletedIds.includes(u.id))
        .map(u => ({ ...u, ...(overrides[u.id] || {}) }))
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
      const userWithFlags = { ...safeUser, is_demo: isDemoUser(safeUser) }
      const token = `standalone_token_${safeUser.id}_${Date.now()}`
      this.setItem('current_user', userWithFlags)
      this.setItem('session_token', token)

      if (userWithFlags.is_demo) {
        this.seedDemoData(userWithFlags)
      }

      return {
        status: 200,
        data: {
          token,
          user: userWithFlags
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
      return { status: 200, data: { ...user, is_demo: isDemoUser(user) } }
    }

    // 4. Auth: /logout
    if (cleanUrl === '/logout') {
      this.removeItem('current_user')
      this.removeItem('session_token')
      return { status: 200, data: { message: 'Logged out successfully' } }
    }

    // All remaining endpoints require an authenticated session
    const activeUser = this.getCurrentUser()
    if (!activeUser && cleanUrl !== '/forgot-password' && cleanUrl !== '/reset-password' && !cleanUrl.startsWith('/certificates/verify/')) {
      return { status: 401, data: { message: 'Unauthenticated.' } }
    }

    // 5. Demo Reset: /demo/reset
    if (cleanUrl === '/demo/reset') {
      if (!activeUser || !isDemoUser(activeUser)) {
        return { status: 403, data: { message: 'Forbidden. Demo reset is restricted to the demo account.' } }
      }
      this.seedDemoData(activeUser)
      return {
        status: 200,
        data: {
          message: 'Presentation demo account successfully reset to 100% completed state (all levels, lessons, challenges, games, and projects completed).',
          user: activeUser
        }
      }
    }

    // 6. Progress: /progress
    if (cleanUrl === '/progress' && method.toLowerCase() === 'get') {
      const user = activeUser!
      const prog = this.getUserProgress(user)
      const levels = (curriculumRaw.levels as any[]).filter(l => l.age_group === user.age_group)
      const curLevel = levels.find(l => l.id === prog.current_level_id) || levels[0]
      const earnedAchievements = isDemoUser(user)
        ? curriculumRaw.achievements
        : (prog.completed_lessons > 0 ? (curriculumRaw.achievements as any[]).slice(0, 1) : [])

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
          achievements: earnedAchievements
        }
      }
    }

    // 7. Journey: /journey (matches backend JourneyService schema completely)
    if (cleanUrl === '/journey' && method.toLowerCase() === 'get') {
      const user = activeUser!
      const prog = this.getUserProgress(user)
      const levels = (curriculumRaw.levels as any[])
        .filter(l => l.age_group === user.age_group)
        .sort((a, b) => (a.order ?? 0) - (b.order ?? 0))
      const completedLessonIds: number[] = prog.completed_lesson_ids || []
      const totalLevels = levels.length

      let prevLevelCompleted = true
      let currentLevel: any = null
      let resumeLevelId: number | null = null
      let resumeLessonId: number | null = null

      const levelsData = levels.map((lvl) => {
        const lessons = lvl.lessons || []
        const lessonIds = lessons.map((ls: any) => ls.id)
        const completedCount = lessonIds.filter((id: number) => completedLessonIds.includes(id)).length
        const isCompleted = lessonIds.length > 0 && completedCount === lessonIds.length
        const isUnlocked = prevLevelCompleted
        let isCurrent = false

        if (isUnlocked && !isCompleted && !currentLevel) {
          isCurrent = true
          currentLevel = lvl
          const nextLesson = lessons.find((ls: any) => !completedLessonIds.includes(ls.id))
          if (nextLesson) {
            resumeLevelId = lvl.id
            resumeLessonId = nextLesson.id
          }
        }

        prevLevelCompleted = isCompleted

        return {
          ...lvl,
          is_unlocked: isUnlocked,
          is_completed: isCompleted,
          is_current: isCurrent,
          lessons_count: lessonIds.length,
          total_lessons_count: lessonIds.length,
          completed_lessons_count: completedCount,
          lessons: lessons.map((ls: any) => ({
            ...ls,
            is_completed: completedLessonIds.includes(ls.id)
          }))
        }
      })

      const completedLevelsCount = levelsData.filter(l => l.is_completed).length
      const isJourneyCompleted = totalLevels > 0 && completedLevelsCount === totalLevels
      const percentage = totalLevels > 0 ? Math.round((completedLevelsCount / totalLevels) * 100) : 0

      if (!currentLevel && levels.length > 0) {
        currentLevel = isJourneyCompleted ? levels[levels.length - 1] : levels[0]
        if (!resumeLessonId && currentLevel?.lessons?.length > 0) {
          resumeLevelId = currentLevel.id
          resumeLessonId = currentLevel.lessons[0].id
        }
      }

      const cert = this.getUserCertificate(user)
      const isTeen = user.age_group === 'teen'
      const earnedAchievements = isDemoUser(user)
        ? curriculumRaw.achievements
        : (completedLessonIds.length > 0 ? (curriculumRaw.achievements as any[]).slice(0, 1) : [])

      return {
        status: 200,
        data: {
          age_group: user.age_group,
          student: {
            ...user,
            xp: prog.xp ?? 0
          },
          path_info: {
            age_group: user.age_group,
            title: isTeen
              ? 'Teen Track: Advanced Programming & Computational Logic'
              : 'Kid Track: Foundations of Computer Science & Visual Coding',
            age_range: isTeen ? 'Ages 11–14' : 'Ages 7–10',
            total_levels: totalLevels,
            expected_duration: isTeen ? `${totalLevels} Levels · ${totalLevels} Modules` : `${totalLevels} Levels · ${totalLevels} Modules`
          },
          progress: {
            completed_levels_count: completedLevelsCount,
            total_levels_count: totalLevels,
            percentage,
            completed_lessons_count: completedLessonIds.length,
            xp: prog.xp ?? 0,
            is_completed: isJourneyCompleted,
            completed_at: prog.journey_completed_at || null
          },
          current_level: currentLevel
            ? {
                id: currentLevel.id,
                order: currentLevel.order,
                name: currentLevel.name,
                description: currentLevel.description,
                difficulty: currentLevel.difficulty
              }
            : null,
          resume_target: {
            level_id: resumeLevelId,
            lesson_id: resumeLessonId,
            url: resumeLevelId && resumeLessonId ? `/learn/${resumeLevelId}/lesson/${resumeLessonId}` : '/learn'
          },
          levels: levelsData,
          achievements: earnedAchievements,
          certificate: cert
        }
      }
    }

    // 8. Levels: /levels
    if (cleanUrl === '/levels' && method.toLowerCase() === 'get') {
      const user = activeUser!
      const prog = this.getUserProgress(user)
      const completedLessonIds: number[] = prog.completed_lesson_ids || []
      const levels = (curriculumRaw.levels as any[])
        .filter(l => l.age_group === user.age_group)
        .sort((a, b) => (a.order ?? 0) - (b.order ?? 0))

      let prevCompleted = true
      const enrichedLevels = levels.map(lvl => {
        const lessonIds = (lvl.lessons || []).map((ls: any) => ls.id)
        const isCompleted = lessonIds.length > 0 && lessonIds.every((id: number) => completedLessonIds.includes(id))
        const isUnlocked = prevCompleted
        prevCompleted = isCompleted
        return {
          ...lvl,
          is_unlocked: isUnlocked,
          is_completed: isCompleted,
          lessons: (lvl.lessons || []).map((ls: any) => ({
            ...ls,
            is_completed: completedLessonIds.includes(ls.id)
          }))
        }
      })
      return { status: 200, data: enrichedLevels }
    }

    // 9. Specific Level: /levels/:id
    const levelMatch = cleanUrl.match(/^\/levels\/(\d+)$/)
    if (levelMatch && method.toLowerCase() === 'get') {
      const user = activeUser!
      const prog = this.getUserProgress(user)
      const completedLessonIds: number[] = prog.completed_lesson_ids || []
      const id = Number(levelMatch[1])
      const level = (curriculumRaw.levels as any[]).find(l => l.id === id) || curriculumRaw.levels[0]
      return {
        status: 200,
        data: {
          ...level,
          lessons: (level.lessons || []).map((ls: any) => ({
            ...ls,
            is_completed: completedLessonIds.includes(ls.id)
          }))
        }
      }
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

    // 11. Complete Lesson: /lessons/:id/complete (deterministic validation matching LessonValidationService)
    const lessonCompleteMatch = cleanUrl.match(/^\/lessons\/(\d+)\/complete$/)
    if (lessonCompleteMatch && method.toLowerCase() === 'post') {
      const user = activeUser!
      const id = Number(lessonCompleteMatch[1])

      let targetLesson: any = null
      for (const lvl of curriculumRaw.levels as any[]) {
        const found = (lvl.lessons || []).find((l: any) => l.id === id)
        if (found) {
          targetLesson = found
          break
        }
      }
      if (!targetLesson) {
        return { status: 404, data: { message: 'Lesson not found.' } }
      }

      if (!targetLesson.content || (typeof targetLesson.content === 'string' && targetLesson.content.trim() === '')) {
        return { status: 422, data: { message: 'Lesson content is empty or unconfigured. Cannot register completion on an empty lesson.' } }
      }

      let steps: any[] = []
      try {
        steps = typeof targetLesson.content === 'string' ? JSON.parse(targetLesson.content) : targetLesson.content
      } catch {
        return { status: 422, data: { message: 'Lesson content is corrupted, empty, or contains invalid JSON structure.' } }
      }
      if (!Array.isArray(steps) || steps.length === 0) {
        return { status: 422, data: { message: 'Lesson content is corrupted, empty, or contains invalid JSON structure.' } }
      }

      const thinkStep = steps.find((s: any) => s?.interactiveType === 'think')
      const tryStep = steps.find((s: any) => s?.interactiveType === 'try' || s?.interactiveType === 'blocks_to_code')

      if (thinkStep) {
        const submittedAnswer = data?.think_answer ?? data?.think_solution
        if (submittedAnswer === undefined || submittedAnswer === null) {
          return { status: 422, data: { message: 'Missing answer for the interactive quiz step.' } }
        }
        if (thinkStep.correct !== undefined && thinkStep.correct !== null && Number(submittedAnswer) !== Number(thinkStep.correct)) {
          return { status: 422, data: { message: 'The submitted quiz answer is incorrect.' } }
        }
      }

      if (tryStep) {
        let commands = data?.try_commands ?? data?.commands ?? data?.solution ?? null
        if (typeof commands === 'string') {
          try { commands = JSON.parse(commands) } catch { commands = null }
        }
        if (!Array.isArray(commands) || commands.length === 0) {
          return { status: 422, data: { message: 'A valid sequence of commands is required to complete the coding activity.' } }
        }
        if (!tryStep.world) {
          return { status: 422, data: { message: 'Lesson world is not properly configured.' } }
        }
        const sim = simulateWorldCommands(tryStep.world, commands)
        if (!sim.success) {
          return { status: 422, data: { message: sim.error || 'Submitted solution did not solve the lesson activity.' } }
        }
      }

      const prog = this.getUserProgress(user)
      let xpAwarded = 0
      if (!prog.completed_lesson_ids.includes(id)) {
        prog.completed_lesson_ids.push(id)
        prog.completed_lessons = prog.completed_lesson_ids.length
        prog.xp = (prog.xp || 0) + 20
        xpAwarded = 20
      }

      const userLevels = (curriculumRaw.levels as any[]).filter(l => l.age_group === user.age_group)
      prog.completed_level_ids = userLevels
        .filter(lvl => (lvl.lessons || []).length > 0 && (lvl.lessons || []).every((ls: any) => prog.completed_lesson_ids.includes(ls.id)))
        .map(lvl => lvl.id)
      prog.journey_completed = userLevels.length > 0 && prog.completed_level_ids.length === userLevels.length
      if (prog.journey_completed && !prog.journey_completed_at) {
        prog.journey_completed_at = new Date().toISOString()
      }

      this.setItem(this.getUserKey(user.id, 'progress'), prog)
      return {
        status: 200,
        data: {
          valid: true,
          message: xpAwarded > 0 ? 'Lesson completed successfully! +20 XP awarded.' : 'Lesson already completed.',
          xp_awarded: xpAwarded,
          next_lesson_id: id + 1
        }
      }
    }

    // 12. Projects: /projects
    if (cleanUrl === '/projects') {
      const user = activeUser!
      if (method.toLowerCase() === 'get') {
        return { status: 200, data: this.getUserProjects(user) }
      }
      if (method.toLowerCase() === 'post') {
        const projects = this.getUserProjects(user)
        const newProj = {
          id: Date.now(),
          title: data?.title || 'New Blank Canvas Project',
          description: data?.description || 'Created in Standalone Mobile Mode',
          project_type: data?.project_type || 'free',
          blocks_data: data?.blocks_data || '{}',
          updated_at: new Date().toISOString()
        }
        projects.unshift(newProj)
        this.setItem(this.getUserKey(user.id, 'projects'), projects)
        return { status: 201, data: newProj }
      }
    }

    // 13. Project Detail: /projects/:id
    const projectMatch = cleanUrl.match(/^\/projects\/(\d+)$/)
    if (projectMatch) {
      const user = activeUser!
      const id = Number(projectMatch[1])
      const projects = this.getUserProjects(user)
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
        this.setItem(this.getUserKey(user.id, 'projects'), projects)
        return { status: 200, data: proj }
      }

      if (method.toLowerCase() === 'delete') {
        const filtered = projects.filter(p => p.id !== id)
        this.setItem(this.getUserKey(user.id, 'projects'), filtered)
        return { status: 200, data: { message: 'Project deleted' } }
      }
    }

    // 14. Challenges: /challenges
    if (cleanUrl === '/challenges' && method.toLowerCase() === 'get') {
      const levelsById = new Map((curriculumRaw.levels as any[]).map(l => [l.id, { id: l.id, name: l.name, order: l.order }]))
      const enriched = (curriculumRaw.challenges as any[]).map(c => ({
        ...c,
        level: c.level || levelsById.get(c.level_id) || null
      }))
      return { status: 200, data: enriched }
    }
    const challengeMatch = cleanUrl.match(/^\/challenges\/(\d+)$/)
    if (challengeMatch && method.toLowerCase() === 'get') {
      const id = Number(challengeMatch[1])
      const ch = (curriculumRaw.challenges as any[]).find(c => c.id === id) || curriculumRaw.challenges[0]
      const lvl = (curriculumRaw.levels as any[]).find(l => l.id === ch.level_id)
      return {
        status: 200,
        data: {
          ...ch,
          level: ch.level || (lvl ? { id: lvl.id, name: lvl.name, order: lvl.order } : null)
        }
      }
    }

    // 15. Code Games: /code-games/:key/progress (returns backend-compatible `progress` array)
    const gameMatch = cleanUrl.match(/^\/code-games\/([^/]+)\/progress$/)
    if (gameMatch) {
      const user = activeUser!
      const gameKey = gameMatch[1]
      const gameData = this.getUserGameData(user, gameKey)
      const completedLevels: number[] = gameData.completed_levels || []
      const progressRows = completedLevels.map(lvlId => ({
        user_id: user.id,
        game_key: gameKey,
        level_id: lvlId,
        completed: true,
        best_command_count: gameData.best_scores?.[lvlId] ?? 1
      }))
      return {
        status: 200,
        data: {
          progress: progressRows,
          completed_levels: completedLevels,
          best_scores: gameData.best_scores || {}
        }
      }
    }

    // 16. Code Games Complete (deterministic simulation matching CodeGameController)
    const gameCompleteMatch = cleanUrl.match(/^\/code-games\/([^/]+)\/levels\/(\d+)\/complete$/)
    if (gameCompleteMatch && method.toLowerCase() === 'post') {
      const user = activeUser!
      const gameKey = gameCompleteMatch[1]
      const lvlId = Number(gameCompleteMatch[2])

      if (!Number.isInteger(lvlId) || lvlId < 1 || lvlId > 5) {
        return { status: 400, data: { error: 'Invalid level identifier.' } }
      }

      const commands = data?.commands
      if (!Array.isArray(commands) || commands.length === 0) {
        return { status: 422, data: { error: 'A non-empty commands array is required to verify this level.' } }
      }

      let sim: { success: boolean; command_count?: number; error?: string }
      if (gameKey === 'cube-counter') {
        sim = simulateCubeCounter(lvlId, commands)
      } else if (gameKey === 'loop-runner') {
        sim = simulateLoopRunner(lvlId, commands)
      } else if (gameKey === 'if-gate') {
        sim = simulateIfGate(lvlId, commands)
      } else {
        return { status: 400, data: { error: 'Unknown game key specified.' } }
      }

      if (!sim.success) {
        return { status: 422, data: { error: sim.error || 'Level solution failed verification.' } }
      }

      const verifiedCount = sim.command_count || 1
      const gameData = this.getUserGameData(user, gameKey)
      if (!gameData.completed_levels.includes(lvlId)) {
        gameData.completed_levels.push(lvlId)
      }
      const prev = gameData.best_scores?.[lvlId]
      gameData.best_scores = gameData.best_scores || {}
      gameData.best_scores[lvlId] = prev ? Math.min(prev, verifiedCount) : verifiedCount
      this.setItem(this.getUserKey(user.id, `game_${gameKey}`), gameData)
      return { status: 200, data: { success: true, verified_command_count: verifiedCount, message: 'Game level verified and recorded' } }
    }

    // 17. Certificates: /certificates/my-certificate, /certificates/claim, verify, download
    if (cleanUrl === '/certificates/my-certificate' && method.toLowerCase() === 'get') {
      const cert = this.getUserCertificate(activeUser!)
      if (!cert) {
        return { status: 404, data: { message: 'No certificate issued yet.' } }
      }
      return { status: 200, data: cert }
    }
    if (cleanUrl === '/certificates/claim' && method.toLowerCase() === 'post') {
      const user = activeUser!
      const existing = this.getUserCertificate(user)
      if (existing) {
        return { status: 200, data: { certificate: existing, message: 'Certificate retrieved.' } }
      }
      const isTeen = user.age_group === 'teen'
      const cert = isDemoUser(user)
        ? buildDemoCertificate(user)
        : {
            id: Date.now(),
            certificate_id: `CK-${isTeen ? 'TEEN' : 'KID'}-2026-${Math.floor(Math.random() * 9000) + 1000}`,
            student_name: user.name,
            learning_path: user.age_group,
            path_title: isTeen ? 'Teen Computer Science & Algorithmic Thinking' : 'Kid Visual Programming & Logic Foundations',
            status: 'active',
            issued_at: new Date().toISOString(),
            metadata: { is_standalone: true }
          }
      this.setItem(this.getUserKey(user.id, 'certificate'), cert)
      return { status: 201, data: { certificate: cert, message: 'Certificate issued successfully!' } }
    }
    if (cleanUrl.startsWith('/certificates/verify/') && method.toLowerCase() === 'get') {
      const requestedId = decodeURIComponent(cleanUrl.replace('/certificates/verify/', ''))
      const cert = activeUser ? this.getUserCertificate(activeUser) : null
      if (cert && cert.certificate_id === requestedId) {
        return { status: 200, data: { valid: true, certificate: cert } }
      }
      return { status: 404, data: { valid: false, message: 'Certificate not found in local storage.' } }
    }
    if (/^\/certificates\/\d+\/download$/.test(cleanUrl) && method.toLowerCase() === 'get') {
      return { status: 503, data: { message: 'PDF download requires an active server connection. Use Print instead in standalone mode.' } }
    }

    // 18. Challenge Attempts: /challenges/:id/attempts (deterministic simulation + duplicate XP protection matching ChallengeController)
    const challengeAttemptMatch = cleanUrl.match(/^\/challenges\/(\d+)\/attempts$/)
    if (challengeAttemptMatch && method.toLowerCase() === 'post') {
      const user = activeUser!
      const challengeId = Number(challengeAttemptMatch[1])
      const challenge = (curriculumRaw.challenges as any[]).find(c => c.id === challengeId)
      if (!challenge) {
        return { status: 404, data: { message: 'Challenge not found.' } }
      }

      let commands: any = data?.commands
      if (!Array.isArray(commands) && typeof data?.submitted_solution === 'string') {
        try {
          const parsed = JSON.parse(data.submitted_solution)
          if (Array.isArray(parsed)) commands = parsed
        } catch {
          commands = null
        }
      }
      if (!Array.isArray(commands) || commands.length === 0) {
        return {
          status: 422,
          data: { message: 'A valid executable command sequence is required to verify this challenge.' }
        }
      }

      const world = buildAuthoritativeChallengeWorld(challenge)
      const sim = simulateWorldCommands(world, commands)
      const effectiveBlocks = Math.max(Number(data?.blocks_used || 0), countNestedCommands(commands))
      const exceededLimit = Boolean(challenge.max_blocks && effectiveBlocks > Number(challenge.max_blocks))
      const isSuccess = sim.success && !exceededLimit

      if (!isSuccess) {
        return {
          status: 422,
          data: {
            success: false,
            passed: false,
            xp_awarded: 0,
            message: exceededLimit
              ? `Solution used ${effectiveBlocks} blocks, exceeding limit of ${challenge.max_blocks}.`
              : (sim.error || 'Submitted solution did not satisfy challenge constraints.')
          }
        }
      }

      const prog = this.getUserProgress(user)
      if (!Array.isArray(prog.completed_challenge_ids)) {
        prog.completed_challenge_ids = []
      }

      let xpAwarded = 0
      if (!prog.completed_challenge_ids.includes(challengeId)) {
        prog.completed_challenge_ids.push(challengeId)
        prog.xp = (prog.xp || 0) + 50
        prog.completed_challenges = Math.min((curriculumRaw.challenges as any[]).length, prog.completed_challenge_ids.length)
        xpAwarded = 50
        this.setItem(this.getUserKey(user.id, 'progress'), prog)
      }

      return {
        status: 201,
        data: {
          success: true,
          passed: true,
          score: 100,
          blocks_used: effectiveBlocks,
          xp_awarded: xpAwarded,
          new_achievements: [],
          message: xpAwarded > 0 ? 'Challenge completed! +50 XP awarded.' : 'Challenge verified (already completed previously; no duplicate XP).'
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

    // 20. Admin Endpoints (Strictly require verified admin role!)
    if (cleanUrl.startsWith('/admin')) {
      if (!activeUser || activeUser.role !== 'admin') {
        return { status: 403, data: { message: 'Forbidden. Administrator privileges required.' } }
      }

      const deletedIds = this.getItem<number[]>('deleted_user_ids', [])
      const overrides = this.getItem<Record<number, Partial<LocalUser>>>('user_overrides', {})
      const registeredUsers = this.getItem<LocalUser[]>('registered_users', [])
      const allActiveUsers = [...DEFAULT_USERS, ...registeredUsers]
        .filter(u => !deletedIds.includes(u.id))
        .map(u => ({ ...u, ...(overrides[u.id] || {}) }))

      if (cleanUrl === '/admin/stats' && method.toLowerCase() === 'get') {
        const students = allActiveUsers.filter(u => u.role === 'student')
        const kidsCount = students.filter(u => u.age_group === 'kid').length
        const teensCount = students.filter(u => u.age_group === 'teen').length
        const allLevels = curriculumRaw.levels as any[]
        const lessonsCount = allLevels.reduce((sum, l) => sum + ((l.lessons || []).length), 0)
        return {
          status: 200,
          data: {
            users_count: allActiveUsers.length,
            students_count: students.length,
            kids_count: kidsCount,
            teens_count: teensCount,
            teachers_count: 0,
            levels_count: allLevels.length,
            lessons_count: lessonsCount,
            challenges_count: (curriculumRaw.challenges as any[]).length,
            projects_count: 4,
            achievements_count: (curriculumRaw.achievements as any[]).length
          }
        }
      }

      if (cleanUrl === '/admin/users' && method.toLowerCase() === 'get') {
        const safeUsers = allActiveUsers.map(({ passwordHash: _p, ...u }) => ({
          ...u,
          created_at: u.created_at || DEFAULT_CREATED_AT
        }))
        return { status: 200, data: safeUsers }
      }

      if (cleanUrl === '/admin/users' && method.toLowerCase() === 'post') {
        const name = String(data?.name || '').trim()
        const email = String(data?.email || '').toLowerCase().trim()
        const password = String(data?.password || '')
        const role: 'student' | 'admin' = data?.role === 'admin' ? 'admin' : 'student'
        const ageGroup: 'kid' | 'teen' = (data?.age_group === 'teen' || data?.age_group === 'teens') ? 'teen' : 'kid'

        if (!name || !email || !email.includes('@') || password.length < 12) {
          return { status: 422, data: { message: 'Valid name, email, and at least 12-character password are required.' } }
        }
        if (allActiveUsers.some(u => u.email.toLowerCase() === email)) {
          return { status: 422, data: { message: 'The email has already been taken.' } }
        }

        const created: LocalUser = {
          id: Math.floor(Math.random() * 9000) + 200,
          name,
          email,
          role,
          age_group: ageGroup,
          passwordHash: hashOfflineSecret(email, password),
          created_at: new Date().toISOString()
        }
        registeredUsers.push(created)
        this.setItem('registered_users', registeredUsers)
        const { passwordHash: _p, ...safeCreated } = created
        return { status: 201, data: safeCreated }
      }

      const adminUserMatch = cleanUrl.match(/^\/admin\/users\/(\d+)$/)
      if (adminUserMatch) {
        const targetId = Number(adminUserMatch[1])
        if (method.toLowerCase() === 'put') {
          const target = allActiveUsers.find(u => u.id === targetId)
          if (!target) return { status: 404, data: { message: 'User not found.' } }
          const nextEmail = data?.email ? String(data.email).toLowerCase().trim() : target.email
          const patch: Partial<LocalUser> = {
            name: data?.name ? String(data.name).trim() : target.name,
            email: nextEmail,
            role: data?.role === 'admin' ? 'admin' : 'student',
            age_group: (data?.age_group === 'teen' || data?.age_group === 'teens') ? 'teen' : 'kid'
          }
          if (data?.password && String(data.password).length >= 12) {
            patch.passwordHash = hashOfflineSecret(nextEmail, String(data.password))
          }
          overrides[targetId] = { ...(overrides[targetId] || {}), ...patch }
          this.setItem('user_overrides', overrides)
          return { status: 200, data: { ...target, ...patch, passwordHash: undefined } }
        }
        if (method.toLowerCase() === 'delete') {
          if (targetId === activeUser.id) {
            return { status: 422, data: { message: 'Cannot delete your own active admin account.' } }
          }
          if (!deletedIds.includes(targetId)) {
            deletedIds.push(targetId)
            this.setItem('deleted_user_ids', deletedIds)
          }
          return { status: 200, data: { message: 'User deleted.' } }
        }
      }

      if (cleanUrl === '/admin/journeys' && method.toLowerCase() === 'get') {
        const students = allActiveUsers.filter(u => u.role === 'student')
        const rows = students.map(s => {
          const { passwordHash: _p, ...safeStudent } = s
          const prog = this.getUserProgress(safeStudent)
          const trackLevels = (curriculumRaw.levels as any[]).filter(l => l.age_group === safeStudent.age_group)
          const total = trackLevels.length
          const completed = (prog.completed_level_ids || []).length
          const pct = total > 0 ? Math.round((completed / total) * 100) : 0
          const cert = this.getUserCertificate(safeStudent)
          return {
            user_id: safeStudent.id,
            name: safeStudent.name,
            email: safeStudent.email,
            age_group: safeStudent.age_group,
            completed_levels_count: completed,
            total_levels_count: total,
            percentage: pct,
            xp: prog.xp ?? 0,
            is_completed: total > 0 && completed >= total,
            certificate: cert
          }
        })
        return { status: 200, data: rows }
      }

      if (cleanUrl === '/admin/certificates' && method.toLowerCase() === 'get') {
        const students = allActiveUsers.filter(u => u.role === 'student')
        const certs: any[] = []
        for (const s of students) {
          const { passwordHash: _p, ...safeStudent } = s
          const cert = this.getUserCertificate(safeStudent)
          if (cert) {
            certs.push({
              ...cert,
              user_id: safeStudent.id,
              user: { id: safeStudent.id, name: safeStudent.name, email: safeStudent.email }
            })
          }
        }
        return { status: 200, data: certs }
      }

      const revokeMatch = cleanUrl.match(/^\/admin\/certificates\/(\d+)\/revoke$/)
      if (revokeMatch && method.toLowerCase() === 'post') {
        const certId = Number(revokeMatch[1])
        for (const s of allActiveUsers) {
          const cert = this.getItem<any>(this.getUserKey(s.id, 'certificate'), null)
          if (cert && cert.id === certId) {
            cert.status = 'revoked'
            cert.revoked_reason = data?.reason || 'Revoked by administrator'
            this.setItem(this.getUserKey(s.id, 'certificate'), cert)
            return { status: 200, data: { message: 'Certificate revoked.', certificate: cert } }
          }
        }
        return { status: 404, data: { message: 'Certificate not found.' } }
      }

      return { status: 404, data: { message: 'Admin endpoint not found.' } }
    }

    if (cleanUrl.startsWith('/teacher')) {
      return { status: 403, data: { message: 'Teacher endpoints have been retired and disabled.' } }
    }

    // Default: pass through to remote network
    return null
  }
}

with open('frontend/src/views/LessonDetailsView.vue', 'r', encoding='utf-8') as f:
    c = f.read()

target1 = """// Interaction States
const isCorrect = ref(false)
const answeredIndex = ref(-1)
const showFeedback = ref(false)"""

replace1 = """// Interaction States
const isCorrect = ref(false)
const answeredIndex = ref(-1)
const showFeedback = ref(false)
const userThinkAnswer = ref<number | null>(null)
const userTryCommands = ref<any[] | null>(null)"""

target2 = """const handleAnswer = (idx: number) => {
  answeredIndex.value = idx
  triggerFeedback(idx === activeStep.value.correct)
}"""

replace2 = """const handleAnswer = (idx: number) => {
  answeredIndex.value = idx
  userThinkAnswer.value = idx
  triggerFeedback(idx === activeStep.value.correct)
}"""

target3 = """    if (engineState.value.status === 'RUNNING') {
      setTimeout(step, 300)
    } else if (engineState.value.status === 'SUCCESS') {
      triggerFeedback(true)
    } else {
      triggerFeedback(false)
    }"""

replace3 = """    if (engineState.value.status === 'RUNNING') {
      setTimeout(step, 300)
    } else if (engineState.value.status === 'SUCCESS') {
      userTryCommands.value = commands
      triggerFeedback(true)
    } else {
      triggerFeedback(false)
    }"""

target4 = """const finishLesson = async () => {
  if (finishing.value) return
  finishing.value = true
  confetti({ particleCount: 150, spread: 80, origin: { y: 0.6 } })
  
  try {
    await api.post(`/lessons/${lesson.value.id}/complete`)
    setTimeout(() => {
      router.push('/learn')
    }, 2000)
  } catch(e) {
    console.error(e)
    finishing.value = false
  }
}"""

replace4 = """const finishLesson = async () => {
  if (finishing.value) return
  finishing.value = true
  confetti({ particleCount: 150, spread: 80, origin: { y: 0.6 } })
  
  if (!userTryCommands.value && workspace) {
    try {
      userTryCommands.value = BlockParser.parseWorkspace(workspace)
    } catch {}
  }

  try {
    await api.post(`/lessons/${lesson.value.id}/complete`, {
      think_answer: userThinkAnswer.value,
      try_commands: userTryCommands.value
    })
    setTimeout(() => {
      router.push('/learn')
    }, 2000)
  } catch(e) {
    console.error(e)
    finishing.value = false
  }
}"""

for t, r, name in [(target1, replace1, 'part 1'), (target2, replace2, 'part 2'), (target3, replace3, 'part 3'), (target4, replace4, 'part 4')]:
    if t in c:
        c = c.replace(t, r)
        print(f"Replaced {name}")
    else:
        print(f"Target not found: {name}")

with open('frontend/src/views/LessonDetailsView.vue', 'w', encoding='utf-8') as f:
    f.write(c)

print('LessonDetailsView updated.')

import codecs
import re

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Normalize newlines
content = content.replace("\r\n", "\n")

# Move executeNext out of handleRun
# First, find the answerQuestion function
old_answer_question = """const answerQuestion = (index: number) => {
  const q = engineState.value.activeQuestion;
  if (!q) return;
  engine.currentState.variables[q.variable] = index + 1; // 1-indexed option
  engine.currentState.status = 'RUNNING';
  engine.currentState.activeQuestion = undefined;
  if (engine.stack.length > 0) engine.stack[engine.stack.length - 1].pc++;
  engineState.value = JSON.parse(JSON.stringify(engine.currentState));
}

let execTimeout: any = null;"""

new_answer_question = """let execTimeout: any = null;

const executeNext = () => {
  engine.step()
  engineState.value = JSON.parse(JSON.stringify(engine.currentState))
  
  if (engineState.value.status === 'RUNNING') {
    execTimeout = setTimeout(executeNext, 300)
  }
}

const answerQuestion = (index: number) => {
  const q = engineState.value.activeQuestion;
  if (!q) return;
  engine.currentState.variables[q.variable] = index + 1; // 1-indexed option
  engine.currentState.status = 'RUNNING';
  engine.currentState.activeQuestion = undefined;
  if (engine.stack.length > 0) engine.stack[engine.stack.length - 1].pc++;
  engineState.value = JSON.parse(JSON.stringify(engine.currentState));
  
  // Resume the execution loop
  if (execTimeout) clearTimeout(execTimeout);
  executeNext();
}"""

content = content.replace(old_answer_question, new_answer_question)

# Now remove the internal executeNext from handleRun
old_handle_run_end = """  engine.loadProgram(commands)
  
  const executeNext = () => {
    engine.step()
    engineState.value = JSON.parse(JSON.stringify(engine.currentState))
    
    if (engineState.value.status === 'RUNNING') {
      execTimeout = setTimeout(executeNext, 300)
    }
  }
  executeNext()
}"""

new_handle_run_end = """  engine.loadProgram(commands)
  
  if (execTimeout) clearTimeout(execTimeout);
  executeNext()
}"""

content = content.replace(old_handle_run_end, new_handle_run_end)

# Let's also add the "Story Completed" visual state for story projects
# Replace the indicator text {{ engineState?.status || 'READY' }} to match SUCCESS
old_indicator = """<span class="text-white text-xs font-bold uppercase">{{ engineState?.status || 'READY' }}</span>"""
new_indicator = """<span class="text-white text-xs font-bold uppercase">{{ engineState?.status === 'SUCCESS' ? 'COMPLETED' : (engineState?.status || 'READY') }}</span>"""
content = content.replace(old_indicator, new_indicator)

# Add a banner for "Completed"
old_error_banner = """              <!-- Runtime Error Indicator -->"""
new_completed_banner = """              <!-- Story Completed Banner -->
              <div v-if="engineState?.status === 'SUCCESS'" class="absolute top-1/4 left-1/2 -translate-x-1/2 w-full max-w-[80%] bg-green-100 border-4 border-green-500 rounded-2xl shadow-2xl p-4 z-50 text-center animate-bounce" dir="ltr">
                <span class="text-4xl mb-2 block">🎉</span>
                <h3 class="font-black text-green-800 text-xl mb-1">Story Completed!</h3>
                <p class="text-green-700 font-bold text-sm leading-snug">You reached the end of the adventure.</p>
              </div>

              <!-- Runtime Error Indicator -->"""
content = content.replace(old_error_banner, new_completed_banner)


with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("ProjectEditorView.vue execution loop updated!")

import codecs
import re

filepath = 'frontend/src/components/tutorial/TutorialOverlay.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

pattern = r'const tooltipStyle = computed\(\(\) => \{.*?(?=  const next = \(\) => \{)'
new_style = """const tooltipStyle = computed(() => {
    if (!targetRect.value || currentStep.value?.position === 'center') {
      return { top: '50%', left: '50%', transform: 'translate(-50%, -50%)', width: '100%', padding: '0 16px', display: 'flex', justifyContent: 'center' }
    }
    const rect = targetRect.value
    const pos = currentStep.value?.position || 'bottom'
    
    // SAFEGUARDS: If target is too big or pushes tooltip offscreen, force it inside the viewport
    if (pos === 'top') {
      let b = window.innerHeight - rect.top + 20
      if (b > window.innerHeight - 150) {
        return { top: '50%', left: '50%', transform: 'translate(-50%, -50%)', width: '100%', padding: '0 16px', display: 'flex', justifyContent: 'center' }
      }
      return { bottom: `${b}px`, left: '0', width: '100%', display: 'flex', justifyContent: 'center', padding: '0 16px' }
    } else {
      let t = rect.bottom + 20
      if (t > window.innerHeight - 200) {
        // Fallback to center if bottom is offscreen
        return { top: '50%', left: '50%', transform: 'translate(-50%, -50%)', width: '100%', padding: '0 16px', display: 'flex', justifyContent: 'center' }
      }
      return { top: `${t}px`, left: '0', width: '100%', display: 'flex', justifyContent: 'center', padding: '0 16px' }
    }
  })
\n"""

if re.search(pattern, content, flags=re.DOTALL):
    content = re.sub(pattern, new_style, content, flags=re.DOTALL)
    with codecs.open(filepath, 'w', 'utf-8') as f:
        f.write(content)
    print("Updated tooltipStyle successfully with regex!")
else:
    print("Could not find the pattern.")

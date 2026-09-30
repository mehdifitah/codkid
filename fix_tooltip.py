import codecs

filepath = 'frontend/src/components/tutorial/TutorialOverlay.vue'
with codecs.open(filepath, 'r', 'utf-8') as f:
    content = f.read()

# We need to rewrite tooltipStyle to prevent it from going offscreen.
old_style = """const tooltipStyle = computed(() => {
    if (!targetRect.value || currentStep.value?.position === 'center') {
      return { top: '50%', left: '50%', transform: 'translate(-50%, -50%)', width: '100%' }
    }
    const rect = targetRect.value
    const pos = currentStep.value?.position || 'bottom'
    
    if (pos === 'top') {
      return { bottom: `${window.innerHeight - rect.top + 20}px`, left: '0', width: '100%', display: 'flex', justifyContent: 'center' }
    } else if (pos === 'bottom') {
      return { top: `${rect.bottom + 20}px`, left: '0', width: '100%', display: 'flex', justifyContent: 'center' }
    }
    
    return { top: '50%', left: '50%', transform: 'translate(-50%, -50%)', width: '100%' }
  })"""

new_style = """const tooltipStyle = computed(() => {
    if (!targetRect.value || currentStep.value?.position === 'center') {
      return { top: '50%', left: '50%', transform: 'translate(-50%, -50%)', width: '100%', padding: '0 16px' }
    }
    const rect = targetRect.value
    const pos = currentStep.value?.position || 'bottom'
    
    // SAFEGUARDS: If target is too big or pushes tooltip offscreen, force it inside the viewport
    let topVal = ''
    let bottomVal = ''
    
    if (pos === 'top') {
      let b = window.innerHeight - rect.top + 20
      if (b > window.innerHeight - 100) b = window.innerHeight / 2
      return { bottom: `${b}px`, left: '0', width: '100%', display: 'flex', justifyContent: 'center', padding: '0 16px' }
    } else {
      let t = rect.bottom + 20
      if (t > window.innerHeight - 200) {
        // Fallback to center if bottom is offscreen
        return { top: '50%', left: '50%', transform: 'translate(-50%, -50%)', width: '100%', padding: '0 16px' }
      }
      return { top: `${t}px`, left: '0', width: '100%', display: 'flex', justifyContent: 'center', padding: '0 16px' }
    }
  })"""

if old_style in content:
    content = content.replace(old_style, new_style)
    with codecs.open(filepath, 'w', 'utf-8') as f:
        f.write(content)
    print("Updated tooltipStyle to be safe!")
else:
    print("Could not find the original tooltipStyle.")

import codecs
import glob

files = [
    'frontend/src/views/CubeCounterView.vue',
    'frontend/src/views/LoopRunnerView.vue',
    'frontend/src/views/IfGateView.vue'
]

for filepath in files:
    with codecs.open(filepath, 'r', 'utf-8') as f:
        content = f.read()

    # The issue: the root div lacks h-full and overflow-y-auto while the layout parent has overflow-hidden.
    old_class = "'px-4 md:px-6 py-6 max-w-7xl mx-auto min-h-[calc(100vh-8rem)] flex flex-col',"
    new_class = "'px-4 md:px-6 py-6 w-full max-w-7xl mx-auto h-full overflow-y-auto flex flex-col pb-safe',"
    
    if old_class in content:
        content = content.replace(old_class, new_class)
        with codecs.open(filepath, 'w', 'utf-8') as f:
            f.write(content)
        print(f"Fixed {filepath}")
    else:
        print(f"Warning: {filepath} did not match the class string.")


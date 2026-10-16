import codecs

filepath = "frontend/src/views/ProjectEditorView.vue"
with codecs.open(filepath, "r", "utf-8") as f:
    content = f.read()

# Make Header super compact on mobile
content = content.replace(
    "'h-auto min-h-[4rem] shrink-0 flex flex-wrap items-center justify-between px-2 py-2 sm:px-6 relative z-20 transition-colors',",
    "'h-12 sm:h-16 shrink-0 flex items-center justify-between px-2 sm:px-6 relative z-20 transition-colors bg-white',"
)
# Fix the title and back button
content = content.replace(
    "flex items-center gap-2 sm:gap-4 mb-2 sm:mb-0",
    "flex items-center gap-2 sm:gap-4"
)
content = content.replace(
    "flex items-center justify-center w-8 h-8 sm:w-10 sm:h-10",
    "flex items-center justify-center w-6 h-6 sm:w-10 sm:h-10 text-sm sm:text-base"
)

# Shrink tools on mobile
content = content.replace(
    "w-full flex justify-center z-40 mb-2 sm:mb-4",
    "w-full flex justify-center z-40 mb-1 sm:mb-4"
)
content = content.replace(
    "bg-white/90 p-1.5 sm:p-2 rounded-2xl shadow-lg border-2 border-slate-200 flex flex-wrap justify-center gap-1.5 sm:gap-2",
    "bg-white/90 p-1 sm:p-2 rounded-xl sm:rounded-2xl shadow-md sm:shadow-lg border sm:border-2 border-slate-200 flex justify-center gap-1 sm:gap-2"
)
content = content.replace(
    "px-2 py-1 sm:px-3 sm:py-1.5 rounded-lg sm:rounded-xl font-bold text-xs sm:text-sm",
    "px-1.5 py-0.5 sm:px-3 sm:py-1.5 rounded-md sm:rounded-xl font-bold text-[10px] sm:text-sm"
)

# Make Maze Section strictly constrained in height on mobile
content = content.replace(
    "'lg:w-[45%] lg:order-2 flex flex-col items-center p-2 sm:p-4 relative w-full shrink-0',",
    "'lg:w-[45%] lg:order-2 flex flex-col items-center p-1 sm:p-4 relative w-full shrink-0', /* No strict height constraints, let grid size dictate */"
)

# Constrain the Grid Max Width so it doesn't get too tall!
# 6x5 grid. If we limit width to 260px on mobile, cells are ~42px, height is 210px.
content = content.replace(
    "grid shadow-2xl relative mx-auto transition-all z-10 w-full max-w-[450px]",
    "grid shadow-xl sm:shadow-2xl relative mx-auto transition-all z-10 w-full max-w-[280px] sm:max-w-[450px] mt-1 sm:mt-8"
)
content = content.replace(
    "gap-1 sm:gap-2 bg-white/90 p-2 sm:p-4 rounded-xl sm:rounded-[2rem] border-[3px] sm:border-4 border-amber-200 shadow-amber-900/20",
    "gap-[2px] sm:gap-2 bg-white/90 p-1 sm:p-4 rounded-lg sm:rounded-[2rem] border-2 sm:border-4 border-amber-200 shadow-amber-900/20"
)

# Icon sizes inside grid
content = content.replace(
    "text-2xl sm:text-4xl drop-shadow-md",
    "text-xl sm:text-4xl drop-shadow-sm sm:drop-shadow-md"
)
content = content.replace(
    "text-sm sm:text-2xl",
    "text-xs sm:text-2xl"
)
content = content.replace(
    "text-3xl sm:text-5xl filter drop-shadow-md block",
    "text-2xl sm:text-5xl filter drop-shadow-sm sm:drop-shadow-md block"
)

# Make Blockly container dynamically fill remaining space!
content = content.replace(
    "'flex-1 lg:order-1 h-[70vh] lg:h-auto min-h-[500px] w-full relative z-0 flex flex-col'",
    "'flex-1 lg:order-1 min-h-[250px] w-full relative z-0 flex flex-col'"
)

# Shrink Bottom Controls
content = content.replace(
    "px-2 py-3 sm:px-4 sm:py-4 shrink-0 z-20 pb-safe transition-colors duration-500 relative",
    "p-2 sm:p-4 shrink-0 z-20 pb-safe transition-colors duration-500 relative"
)
content = content.replace(
    "py-2 sm:py-3.5 rounded-lg sm:rounded-xl font-black text-base sm:text-xl",
    "py-1.5 sm:py-3.5 rounded-md sm:rounded-xl font-black text-sm sm:text-xl"
)
content = content.replace(
    "bg-green-500 hover:bg-green-400 border-b-2 sm:border-b-4 border-green-700",
    "bg-green-500 hover:bg-green-400 border-b sm:border-b-4 border-green-700"
)
content = content.replace(
    "py-2 sm:py-3.5 rounded-lg sm:rounded-xl font-black text-sm sm:text-lg border-b-2 sm:border-b-4",
    "py-1.5 sm:py-3.5 rounded-md sm:rounded-xl font-black text-xs sm:text-lg border-b sm:border-b-4"
)

# Global layout container
content = content.replace(
    "<div class=\"min-h-screen flex flex-col bg-slate-50 relative\"",
    "<div class=\"h-[100dvh] flex flex-col bg-slate-50 relative overflow-hidden\""
)
# Flex layout wrap
content = content.replace(
    "<div class=\"flex-1 flex flex-col lg:flex-row w-full mx-auto\">",
    "<div class=\"flex-1 flex flex-col lg:flex-row w-full mx-auto overflow-hidden\">"
)

with codecs.open(filepath, "w", "utf-8") as f:
    f.write(content)

print("Super compact mobile layout applied!")

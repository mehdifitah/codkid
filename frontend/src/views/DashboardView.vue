<template>
  <div class="p-4 sm:p-6 space-y-6 sm:space-y-8 min-h-full max-w-lg mx-auto pb-32">
    <!-- Loading State while progress hydrates from API -->
    <div v-if="loading" id="dashboard-loading-skeleton" class="flex flex-col items-center justify-center py-24 text-center animate-pulse" :class="theme === 'kids' ? 'text-[#c3e6ed]' : 'text-slate-300'">
      <div class="text-6xl mb-4 animate-bounce">🚀</div>
      <h1 class="text-xl font-black tracking-wide">{{ t('loading') || 'Loading Mission Dashboard...' }}</h1>
      <div class="w-32 h-2 bg-cyan-400/30 rounded-full mt-4 overflow-hidden">
        <div class="w-full h-full bg-cyan-400 rounded-full animate-[pulse_1s_infinite]"></div>
      </div>
    </div>

    <template v-else>
      <!-- ============================================== -->
      <!-- KIDS THEME (Ages 7-10) - "Playful 3D Adventure" -->
      <!-- ============================================== -->
      <template v-if="theme === 'kids'">
      
      <!-- Top Hero Card (Orange) -->
      <div class="bg-gradient-to-br from-[#ffb47b] to-[#ff7e60] rounded-[2.5rem] p-6 sm:p-8 text-white shadow-[0_15px_30px_rgba(255,126,96,0.3)] relative overflow-hidden">
        
        <!-- Animated 3D Rocket SVG -->
        <svg viewBox="0 0 200 200" class="absolute -top-10 -end-8 w-44 h-44 drop-shadow-[0_20px_20px_rgba(0,0,0,0.2)] animate-[float_4s_ease-in-out_infinite] origin-center rotate-45 opacity-90 z-0">
          <defs>
            <linearGradient id="rocketBody" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#ffffff"/><stop offset="100%" stop-color="#cbd5e1"/></linearGradient>
            <linearGradient id="rocketFin" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#60a5fa"/><stop offset="100%" stop-color="#2563eb"/></linearGradient>
            <linearGradient id="rocketNose" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#f87171"/><stop offset="100%" stop-color="#dc2626"/></linearGradient>
          </defs>
          <!-- Fire -->
          <path d="M70,140 C80,180 90,200 100,200 C110,200 120,180 130,140 Z" fill="#fb923c" class="animate-pulse" />
          <path d="M80,140 C90,170 95,180 100,180 C105,180 110,170 120,140 Z" fill="#fde047" class="animate-pulse" style="animation-delay: 0.1s" />
          <!-- Fins -->
          <path d="M60,100 L20,140 L60,140 Z" fill="url(#rocketFin)"/>
          <path d="M140,100 L180,140 L140,140 Z" fill="url(#rocketFin)"/>
          <path d="M90,110 L100,150 L110,110 Z" fill="url(#rocketFin)"/>
          <!-- Body -->
          <path d="M60,60 C60,20 100,10 100,10 C100,10 140,20 140,60 L140,140 L60,140 Z" fill="url(#rocketBody)"/>
          <!-- Nose -->
          <path d="M60,60 C60,20 100,10 100,10 C100,10 140,20 140,60 C120,70 80,70 60,60 Z" fill="url(#rocketNose)"/>
          <!-- Window -->
          <circle cx="100" cy="85" r="18" fill="#bae6fd" stroke="#0284c7" stroke-width="5"/>
          <circle cx="95" cy="80" r="5" fill="#ffffff" opacity="0.6"/>
        </svg>

        <h1 class="text-3xl sm:text-4xl font-black mb-3 drop-shadow-md relative z-10">{{ $t("hi_name", { name: firstName }) }}</h1>
        <p class="font-bold text-orange-50 text-base sm:text-lg drop-shadow-sm leading-tight flex items-center relative z-10">
          {{ $t("next_mission_ready") }} <br>
        </p>
        <p class="font-black text-white text-lg sm:text-xl drop-shadow-sm mt-1 relative z-10">"{{ currentLevelName }}"!</p>
      </div>

      <!-- Dedicated Graduation Demo Certificate Card -->
      <div v-if="auth.isDemo || auth.user?.is_demo" class="mt-6">
        <RouterLink 
          id="get-my-certificate-btn"
          to="/certificate"
          class="block bg-gradient-to-r from-amber-400 via-orange-500 to-amber-500 rounded-[2.5rem] p-5 sm:p-6 text-white shadow-xl shadow-orange-500/30 border-2 border-amber-300 hover:scale-[1.02] active:scale-95 transition-all group relative overflow-hidden"
        >
          <div class="flex items-center justify-between">
            <div class="flex items-center gap-4">
              <div class="w-14 h-14 rounded-2xl bg-white/20 backdrop-blur-md flex items-center justify-center text-3xl shadow-inner group-hover:scale-110 transition-transform">
                🎓
              </div>
              <div class="text-left rtl:text-right">
                <div class="text-[10px] sm:text-xs font-black uppercase tracking-widest text-amber-100 flex items-center gap-1.5">
                  <span class="w-2 h-2 rounded-full bg-emerald-400 animate-ping"></span>
                  Graduation Presentation Demo
                </div>
                <h3 class="text-xl sm:text-2xl font-black text-white mt-0.5">
                  Get My Certificate
                </h3>
                <p class="text-xs text-orange-100/90 font-semibold mt-0.5">
                  One-click instant preview &amp; genuine PDF download
                </p>
              </div>
            </div>
            <div class="hidden sm:flex items-center gap-2 bg-white/20 px-4 py-2.5 rounded-2xl text-xs font-black uppercase tracking-wider backdrop-blur-sm group-hover:bg-white/30 transition-all shrink-0">
              <span>View &amp; Download</span>
              <span>&rarr;</span>
            </div>
          </div>
        </RouterLink>
      </div>

      <!-- {{ $t("achievements") }} Stats Board (Dark Teal) -->
      <div class="bg-[#184554] rounded-[2.5rem] p-6 pb-8 shadow-xl shadow-black/20 border-t-2 border-[#29718a] relative mt-10">
        <div class="absolute -top-5 left-1/2 transform -translate-x-1/2 bg-[#1c5d6e] text-white font-black px-6 py-2 rounded-full shadow-lg border border-[#448ea6] text-sm tracking-widest uppercase whitespace-nowrap">
          {{ $t("achievements") }}
        </div>
        
        <div class="flex justify-around items-end pt-6">
          <div class="text-center group">
            <div class="h-16 w-16 mx-auto rounded-2xl flex items-center justify-center mb-3 transition-transform group-hover:-translate-y-2 group-hover:scale-105 duration-300">
              <!-- Glowing Lightning SVG -->
              <svg viewBox="0 0 100 100" class="w-full h-full drop-shadow-[0_0_15px_rgba(56,189,248,0.8)] animate-[float-straight_3s_ease-in-out_infinite]" style="animation-delay: 0.2s">
                <defs>
                  <linearGradient id="bolt" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#93c5fd"/><stop offset="50%" stop-color="#38bdf8"/><stop offset="100%" stop-color="#6366f1"/></linearGradient>
                </defs>
                <path d="M55,10 L20,55 L45,55 L35,90 L80,40 L50,40 Z" fill="url(#bolt)"/>
                <path d="M52,15 L25,52 L42,52 L38,82 L70,43 L48,43 Z" fill="#ffffff" opacity="0.4"/>
              </svg>
            </div>
            <p id="dashboard-xp-count" class="text-2xl font-black text-white">{{ progress?.xp || 0 }}</p>
            <p class="text-[10px] font-bold text-[#9ad1de] uppercase tracking-widest mt-0.5">{{ $t("xp") }}</p>
          </div>
          
          <div class="text-center group">
            <div class="h-16 w-16 mx-auto rounded-2xl flex items-center justify-center mb-3 transition-transform group-hover:-translate-y-2 group-hover:scale-105 duration-300">
              <!-- Medal/Star SVG -->
              <svg viewBox="0 0 100 100" class="w-full h-full drop-shadow-[0_8px_10px_rgba(0,0,0,0.3)] animate-[float-straight_3s_ease-in-out_infinite]" style="animation-delay: 0.5s">
                <defs>
                  <linearGradient id="ribbon" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#818cf8"/><stop offset="100%" stop-color="#4338ca"/></linearGradient>
                  <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#fef08a"/><stop offset="100%" stop-color="#d97706"/></linearGradient>
                  <linearGradient id="rosette" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#fca5a5"/><stop offset="100%" stop-color="#e11d48"/></linearGradient>
                </defs>
                <path d="M30,50 L20,95 L35,85 L50,95 L50,50 Z" fill="url(#ribbon)"/>
                <path d="M70,50 L80,95 L65,85 L50,95 L50,50 Z" fill="url(#ribbon)"/>
                <circle cx="50" cy="40" r="30" fill="url(#rosette)" stroke="#9f1239" stroke-width="2"/>
                <circle cx="50" cy="40" r="22" fill="url(#gold)"/>
                <path d="M50,25 L55,35 L66,35 L57,42 L60,52 L50,46 L40,52 L43,42 L34,35 L45,35 Z" fill="#fffbeb"/>
              </svg>
            </div>
            <p id="dashboard-missions-count" class="text-2xl font-black text-white">{{ progress?.completed_lessons || 0 }}</p>
            <p class="text-[10px] font-bold text-[#9ad1de] uppercase tracking-widest mt-0.5">{{ $t('missions') }}</p>
          </div>
          
          <div class="text-center group">
            <div class="h-16 w-16 mx-auto rounded-2xl flex items-center justify-center mb-3 transition-transform group-hover:-translate-y-2 group-hover:scale-105 duration-300">
              <!-- Golden Trophy SVG -->
              <svg viewBox="0 0 100 100" class="w-full h-full drop-shadow-[0_8px_10px_rgba(0,0,0,0.3)] animate-[float-straight_3s_ease-in-out_infinite]" style="animation-delay: 0.8s">
                <defs>
                  <linearGradient id="trophyGold" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#fef08a"/><stop offset="100%" stop-color="#b45309"/></linearGradient>
                  <linearGradient id="trophyBase" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#94a3b8"/><stop offset="100%" stop-color="#334155"/></linearGradient>
                </defs>
                <path d="M30,80 L70,80 L75,95 L25,95 Z" fill="url(#trophyBase)"/>
                <rect x="42" y="65" width="16" height="15" fill="url(#trophyGold)"/>
                <path d="M30,30 C5,30 5,60 35,50" fill="none" stroke="url(#trophyGold)" stroke-width="8" stroke-linecap="round"/>
                <path d="M70,30 C95,30 95,60 65,50" fill="none" stroke="url(#trophyGold)" stroke-width="8" stroke-linecap="round"/>
                <path d="M20,15 L80,15 C80,55 60,65 50,65 C40,65 20,55 20,15 Z" fill="url(#trophyGold)"/>
                <ellipse cx="50" cy="15" rx="30" ry="6" fill="#fef08a"/>
                <path d="M35,25 Q50,45 65,25" fill="none" stroke="#fffbeb" stroke-width="2" opacity="0.4"/>
              </svg>
            </div>
            <p class="text-2xl font-black text-white">{{ stats?.unlocked_achievements || 0 }}</p>
            <p class="text-[10px] font-bold text-[#9ad1de] uppercase tracking-widest mt-0.5">{{ $t("badges") }}</p>
          </div>
        </div>
      </div>

      <!-- Level / Map Area -->
      <div class="relative mt-8">
        <div class="absolute -top-12 start-2 text-4xl font-black text-[#c3e6ed] drop-shadow-md rotate-[-5deg]">{{ currentLevelDisplay }}</div>
        
        <div class="bg-[#266b80] rounded-[2.5rem] p-6 shadow-xl shadow-black/20 border-t-2 border-[#3b9aad] relative overflow-hidden flex flex-col sm:flex-row gap-6">
          <!-- Animated Map Image area -->
          <div class="flex-1 bg-[#f4d193] rounded-3xl p-4 border-4 border-[#e0b771] relative min-h-[160px] shadow-inner flex items-center justify-center overflow-hidden group">
             <!-- Path SVG -->
             <svg class="absolute inset-0 w-full h-full opacity-40" viewBox="0 0 200 150" fill="none" stroke="#d49c48" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="10 15">
                <path d="M30 120 Q 60 140, 90 100 T 160 50 Q 190 30, 170 80" />
             </svg>
             <!-- Location Marker 1 -->
             <svg viewBox="0 0 50 70" class="absolute top-4 start-8 w-10 h-10 drop-shadow-lg animate-[float-straight_2s_ease-in-out_infinite]">
                <path d="M25,5 C10,5 0,15 0,30 C0,50 25,70 25,70 C25,70 50,50 50,30 C50,15 40,5 25,5 Z" fill="#3b82f6"/>
                <circle cx="25" cy="25" r="10" fill="#ffffff"/>
             </svg>
             <!-- Location Marker 2 (Active) -->
             <svg viewBox="0 0 50 70" class="absolute bottom-6 end-8 w-12 h-12 drop-shadow-[0_0_15px_rgba(239,68,68,0.6)] animate-[float-straight_2.5s_ease-in-out_infinite]">
                <path d="M25,5 C10,5 0,15 0,30 C0,50 25,70 25,70 C25,70 50,50 50,30 C50,15 40,5 25,5 Z" fill="#ef4444"/>
                <circle cx="25" cy="25" r="10" fill="#ffffff"/>
                <circle cx="25" cy="25" r="4" fill="#ef4444" class="animate-ping"/>
             </svg>
             <!-- Central Floating Crystal -->
             <svg viewBox="0 0 100 100" class="absolute top-1/2 left-1/2 transform -translate-x-1/2 -translate-y-1/2 w-16 h-16 drop-shadow-[0_0_20px_rgba(167,139,250,0.8)] opacity-80 animate-[spin_10s_linear_infinite]">
                <polygon points="50,10 75,40 50,90 25,40" fill="#c084fc"/>
                <polygon points="50,10 75,40 50,60 25,40" fill="#e879f9"/>
                <polygon points="50,10 60,40 50,90 40,40" fill="#fbcfe8" opacity="0.5"/>
             </svg>
          </div>

          <div class="flex-1 flex flex-col justify-center text-center sm:text-left relative z-10">
            <p class="text-xs font-black text-[#c3e6ed] uppercase tracking-widest mb-1">{{ $t('current') }}:</p>
            <h2 class="text-xl sm:text-2xl font-black text-white mb-6 leading-tight">{{ currentLevelName }}</h2>
            <RouterLink to="/learn" class="w-full text-center py-4 bg-gradient-to-r from-[#36d1dc] to-[#5b86e5] text-white font-black text-xl rounded-full shadow-[0_0_20px_rgba(54,209,220,0.6)] active:scale-95 transition-all transform hover:-translate-y-1 border border-cyan-200">{{ $t('play') }}</RouterLink>
          </div>
        </div>
      </div>

      <!-- Journey Roadmap Card for Kids -->
      <RouterLink to="/journey" class="block bg-[#184554] rounded-[2.5rem] p-6 shadow-xl border-t-2 border-[#29718a] hover:bg-[#1f5263] transition-all group mt-6 relative overflow-hidden">
        <div class="flex items-center justify-between">
          <div>
            <div class="text-xs font-black text-[#c3e6ed] uppercase tracking-widest mb-1">🗺️ 12-Level Roadmap</div>
            <h3 class="text-xl font-black text-white">My Learning Journey</h3>
            <p class="text-xs text-[#96cdd9] mt-1">See your unlocked levels and earn your official certificate!</p>
          </div>
          <div class="text-4xl group-hover:scale-110 transition-transform">
            🎓
          </div>
        </div>
      </RouterLink>

      <!-- Explore Modules (Horizontal Scrollable List) -->
      <h3 class="font-black text-white text-xl mt-10 mb-4 tracking-tight px-2 drop-shadow-md">{{ $t('explore') }}</h3>
      <div class="flex overflow-x-auto gap-4 pb-6 -mx-6 px-6 snap-x hide-scrollbar" style="scroll-behavior: smooth; -webkit-overflow-scrolling: touch;">
        
        <RouterLink to="/journey" class="min-w-[140px] snap-center bg-[#184554] rounded-[2rem] p-6 border-t-2 border-[#29718a] shadow-xl flex flex-col items-center justify-center group hover:bg-[#1f5263] transition-transform transform hover:-translate-y-2 relative overflow-hidden shrink-0">
          <div class="absolute inset-0 bg-gradient-to-br from-emerald-400/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
          <span class="text-5xl mb-3 group-hover:scale-110 transition-transform duration-300 drop-shadow-[0_0_15px_rgba(52,211,153,0.8)]">🗺️</span>
          <h3 class="font-black text-white text-base relative z-10">Journey</h3>
        </RouterLink>
          
          <RouterLink to="/code-games" class="min-w-[140px] snap-center bg-[#184554] rounded-[2rem] p-6 border-t-2 border-[#29718a] shadow-xl flex flex-col items-center justify-center group hover:bg-[#1f5263] transition-transform transform hover:-translate-y-2 relative overflow-hidden shrink-0">
            <div class="absolute inset-0 bg-gradient-to-br from-cyan-400/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
            <span class="text-5xl mb-3 group-hover:scale-110 transition-transform duration-300 drop-shadow-[0_0_15px_rgba(34,211,238,0.8)]">🎮</span>
            <h3 class="font-black text-white text-base relative z-10">{{ $t('games') }}</h3>
          </RouterLink>
          
          <RouterLink to="/projects" class="min-w-[140px] snap-center bg-[#184554] rounded-[2rem] p-6 border-t-2 border-[#29718a] shadow-xl flex flex-col items-center justify-center group hover:bg-[#1f5263] transition-transform transform hover:-translate-y-2 relative overflow-hidden shrink-0">
            <div class="absolute inset-0 bg-gradient-to-br from-pink-400/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
            <span class="text-5xl mb-3 group-hover:scale-110 transition-transform duration-300 drop-shadow-[0_0_15px_rgba(244,114,182,0.8)]">🚀</span>
            <h3 class="font-black text-white text-base relative z-10">{{ $t('projects') }}</h3>
          </RouterLink>
          
          <RouterLink to="/challenges" class="min-w-[140px] snap-center bg-[#184554] rounded-[2rem] p-6 border-t-2 border-[#29718a] shadow-xl flex flex-col items-center justify-center group hover:bg-[#1f5263] transition-transform transform hover:-translate-y-2 relative overflow-hidden shrink-0">
            <div class="absolute inset-0 bg-gradient-to-br from-yellow-400/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
            <span class="text-5xl mb-3 group-hover:scale-110 transition-transform duration-300 drop-shadow-[0_0_15px_rgba(250,204,21,0.8)]">🎯</span>
            <h3 class="font-black text-white text-base relative z-10">{{ $t('challenges') }}</h3>
          </RouterLink>

          <RouterLink to="/achievements" class="min-w-[140px] snap-center bg-[#184554] rounded-[2rem] p-6 border-t-2 border-[#29718a] shadow-xl flex flex-col items-center justify-center group hover:bg-[#1f5263] transition-transform transform hover:-translate-y-2 relative overflow-hidden shrink-0">
            <div class="absolute inset-0 bg-gradient-to-br from-purple-400/10 to-transparent opacity-0 group-hover:opacity-100 transition-opacity"></div>
            <span class="text-5xl mb-3 group-hover:scale-110 transition-transform duration-300 drop-shadow-[0_0_15px_rgba(168,85,247,0.8)]">🏆</span>
            <h3 class="font-black text-white text-base relative z-10">{{ $t('awards') }}</h3>
          </RouterLink>

        </div>
      </template>


    <!-- ============================================== -->
    <!-- TEEN THEME (Ages 11-14) - "Pro Cyber/Tech"     -->
    <!-- ============================================== -->
    <template v-else>
      <!-- Hero -->
      <div class="relative overflow-hidden bg-slate-900 rounded-[2rem] p-8 shadow-2xl border border-slate-800 group">
        <!-- Animated glow background -->
        <div class="absolute -inset-1 bg-gradient-to-r from-indigo-500 to-cyan-500 rounded-[2rem] blur opacity-20 group-hover:opacity-30 transition duration-1000"></div>
        <div class="relative z-10">
          <h1 class="text-3xl font-extrabold tracking-tighter text-white mb-1">{{ t('welcome_name', { name: firstName }) }}</h1>
          <p class="text-indigo-300 font-medium tracking-wide text-sm">{{ t('system_ready') }}</p>
        </div>
        <div class="absolute end-0 bottom-0 opacity-10 text-8xl transform translate-x-4 translate-y-4 font-mono font-black select-none pointer-events-none">
          {;}
        </div>
      </div>

      <!-- Dedicated Graduation Demo Certificate Card for Teen -->
      <div v-if="auth.isDemo || auth.user?.is_demo" class="mt-6">
        <RouterLink 
          id="get-my-certificate-btn-teen"
          to="/certificate"
          class="block bg-gradient-to-r from-indigo-600 via-purple-600 to-amber-500 rounded-[2rem] p-5 sm:p-6 text-white shadow-xl shadow-indigo-600/30 border-2 border-amber-400/60 hover:scale-[1.02] active:scale-95 transition-all group relative overflow-hidden"
        >
          <div class="flex items-center justify-between">
            <div class="flex items-center gap-4">
              <div class="w-14 h-14 rounded-2xl bg-white/10 backdrop-blur-md flex items-center justify-center text-3xl shadow-inner group-hover:scale-110 transition-transform border border-white/20">
                🎓
              </div>
              <div class="text-left rtl:text-right">
                <div class="text-[10px] sm:text-xs font-black uppercase tracking-widest text-amber-300 flex items-center gap-1.5">
                  <span class="w-2 h-2 rounded-full bg-emerald-400 animate-ping"></span>
                  Graduation Presentation Demo
                </div>
                <h3 class="text-xl sm:text-2xl font-black text-white mt-0.5">
                  Get My Certificate
                </h3>
                <p class="text-xs text-slate-200 font-semibold mt-0.5">
                  One-click instant preview &amp; genuine PDF download
                </p>
              </div>
            </div>
            <div class="hidden sm:flex items-center gap-2 bg-white/20 px-4 py-2.5 rounded-2xl text-xs font-black uppercase tracking-wider backdrop-blur-sm group-hover:bg-white/30 transition-all shrink-0">
              <span>View &amp; Download</span>
              <span>&rarr;</span>
            </div>
          </div>
        </RouterLink>
      </div>

      <!-- Stats Overview -->
      <div class="grid grid-cols-2 gap-4 mt-6">
        <!-- Progress Module -->
        <div class="col-span-2 bg-slate-900/50 backdrop-blur-xl rounded-[2rem] p-6 border border-slate-800 shadow-xl relative overflow-hidden">
          <div class="absolute top-0 end-0 p-6 opacity-30 ltr:end-0 rtl:left-0">
            <svg class="w-12 h-12 text-indigo-500" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="1.5" d="M13 10V3L4 14h7v7l9-11h-7z"></path></svg>
          </div>
          <div class="relative z-10">
            <p class="text-xs font-bold text-slate-500 uppercase tracking-widest mb-1">{{ t('active_module') }}</p>
            <h2 class="font-bold text-slate-100 text-lg mb-6 truncate pe-12">{{ currentLevelName }}</h2>
            
            <div class="flex items-end space-x-2 mb-6">
              <span class="text-4xl font-black text-transparent bg-clip-text bg-gradient-to-r from-indigo-400 to-cyan-400">{{ progress?.xp || 0 }}</span>
              <span class="text-sm font-bold text-slate-500 pb-1 uppercase tracking-widest">{{ t('xp') }}</span>
            </div>

            <RouterLink to="/learn" class="block w-full text-center py-3.5 px-4 bg-indigo-500 hover:bg-indigo-400 text-white font-bold rounded-xl transition-all shadow-[0_0_20px_rgba(99,102,241,0.3)] hover:shadow-[0_0_25px_rgba(99,102,241,0.5)]">
              {{ t('resume_module') }}
            </RouterLink>
          </div>
        </div>

        <!-- Learning Journey Full Card for Teens -->
        <RouterLink to="/journey" class="col-span-2 bg-gradient-to-r from-indigo-950/80 via-slate-900 to-slate-900 rounded-[2rem] p-6 border border-indigo-500/40 shadow-xl relative overflow-hidden group hover:border-indigo-400 transition-all">
          <div class="flex items-center justify-between">
            <div>
              <div class="flex items-center gap-2 mb-1">
                <span class="text-xs font-black uppercase tracking-wider text-cyan-400">Personal Learning Journey</span>
                <span class="px-2 py-0.5 rounded text-[10px] font-bold uppercase bg-cyan-400/10 text-cyan-300 border border-cyan-400/20">
                  16 Levels
                </span>
              </div>
              <h3 class="text-lg font-black text-white">Full Curriculum Roadmap & Certificate</h3>
              <p class="text-xs text-slate-400 mt-1">Track sequential progression, capstone requirements, and verified graduation credential.</p>
            </div>
            <div class="text-4xl shrink-0 group-hover:scale-110 transition-transform">
              🗺️
            </div>
          </div>
        </RouterLink>

        <!-- Activity Cards -->
        <RouterLink to="/code-games" class="bg-slate-900/50 backdrop-blur-md hover:bg-slate-800/80 transition-all duration-300 rounded-[1.5rem] p-5 border border-slate-800 shadow-lg group flex flex-col justify-between">
          <div>
            <div class="h-10 w-10 rounded-full bg-slate-800 border border-slate-700 flex items-center justify-center text-orange-400 mb-4 group-hover:scale-110 transition-transform shadow-[0_0_15px_rgba(249,115,22,0.2)]">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M14.752 11.168l-3.197-2.132A1 1 0 0010 9.87v4.263a1 1 0 001.555.832l3.197-2.132a1 1 0 000-1.664z"></path><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
            </div>
            <h3 class="font-bold text-slate-200 text-sm tracking-wide">{{ t('games') }}</h3>
          </div>
          <p class="text-xs font-bold text-orange-400 uppercase tracking-widest mt-2">{{ $t('play_and_learn') }} &rarr;</p>
        </RouterLink>

        <RouterLink to="/challenges" class="bg-slate-900/50 backdrop-blur-md hover:bg-slate-800/80 transition-all duration-300 rounded-[1.5rem] p-5 border border-slate-800 shadow-lg group">
          <div class="h-10 w-10 rounded-full bg-slate-800 border border-slate-700 flex items-center justify-center text-indigo-400 mb-4 group-hover:scale-110 transition-transform">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"></path></svg>
          </div>
          <h3 class="font-bold text-slate-200 text-sm tracking-wide">{{ t('challenges') }}</h3>
          <p class="text-2xl font-black text-slate-100 mt-1">{{ progress?.completed_challenges || 0 }} <span class="text-xs font-bold text-slate-600 uppercase">{{ t('done') }}</span></p>
        </RouterLink>

        <!-- {{ $t("achievements") }} Card -->
        <div class="bg-slate-900/50 backdrop-blur-md hover:bg-slate-800/80 transition-all duration-300 rounded-[1.5rem] p-5 border border-slate-800 shadow-lg group">
          <div class="h-10 w-10 rounded-full bg-slate-800 border border-slate-700 flex items-center justify-center text-yellow-400 mb-4 group-hover:scale-110 transition-transform shadow-[0_0_15px_rgba(250,204,21,0.2)]">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M5 3v4M3 5h4M6 17v4m-2-2h4m5-16l2.286 6.857L21 12l-5.714 2.143L13 21l-2.286-6.857L5 12l5.714-2.143L13 3z"></path></svg>
          </div>
          <h3 class="font-bold text-slate-200 text-sm tracking-wide">{{ t('achievements') }}</h3>
          <p class="text-2xl font-black text-slate-100 mt-1">{{ stats?.unlocked_achievements || 0 }} <span class="text-xs font-bold text-slate-600 uppercase">{{ t('unlocked') }}</span></p>
        </div>

        <!-- Projects Card -->
        <RouterLink to="/projects" class="bg-slate-900/50 backdrop-blur-md hover:bg-slate-800/80 transition-all duration-300 rounded-[1.5rem] p-5 border border-slate-800 shadow-lg group">
          <div class="h-10 w-10 rounded-full bg-slate-800 border border-slate-700 flex items-center justify-center text-emerald-400 mb-4 group-hover:scale-110 transition-transform shadow-[0_0_15px_rgba(52,211,153,0.2)]">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 11H5m14 0a2 2 0 012 2v6a2 2 0 01-2 2H5a2 2 0 01-2-2v-6a2 2 0 012-2m14 0V9a2 2 0 00-2-2M5 11V9a2 2 0 002-2m0 0V5a2 2 0 012-2h6a2 2 0 012 2v2M7 7h10"></path></svg>
          </div>
          <h3 class="font-bold text-slate-200 text-sm tracking-wide">{{ t('projects') }}</h3>
          <p class="text-xs font-bold text-slate-500 mt-1 uppercase tracking-widest mt-2">{{ t('build_apps') }}</p>
        </RouterLink>

        <!-- Code Lab Card -->
        <RouterLink to="/code-lab" class="bg-slate-900/50 backdrop-blur-md hover:bg-slate-800/80 transition-all duration-300 rounded-[1.5rem] p-5 border border-slate-800 shadow-lg group flex flex-col justify-between">
          <div>
            <div class="h-10 w-10 rounded-full bg-slate-800 border border-slate-700 flex items-center justify-center text-cyan-400 mb-4 group-hover:scale-110 transition-transform">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 20l4-16m4 4l4 4-4 4M6 16l-4-4 4-4"></path></svg>
            </div>
            <h3 class="font-bold text-slate-200 text-sm tracking-wide">{{ t('code_lab') }}</h3>
          </div>
          <p class="text-xs font-bold text-slate-500 uppercase tracking-widest mt-2">{{ t('workspace') }}</p>
        </RouterLink>

        <!-- Certificate Card -->
        <RouterLink to="/certificate" class="bg-slate-900/50 backdrop-blur-md hover:bg-slate-800/80 transition-all duration-300 rounded-[1.5rem] p-5 border border-slate-800 shadow-lg group flex flex-col justify-between">
          <div>
            <div class="h-10 w-10 rounded-full bg-slate-800 border border-slate-700 flex items-center justify-center text-purple-400 mb-4 group-hover:scale-110 transition-transform shadow-[0_0_15px_rgba(168,85,247,0.2)]">
              <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 14l9-5-9-5-9 5 9 5z"></path></svg>
            </div>
            <h3 class="font-bold text-slate-200 text-sm tracking-wide">{{ t('certificate') }}</h3>
          </div>
          <p class="text-xs font-bold text-purple-400 uppercase tracking-widest mt-2">{{ t('view_award') }}</p>
        </RouterLink>
      </div>
    </template>
    </template>
    <div class="h-40 w-full shrink-0"></div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { RouterLink } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import api from '../services/api'
import { useI18n } from 'vue-i18n'

const { t } = useI18n()
const auth = useAuthStore()
const theme = computed(() => auth.theme)
const firstName = computed(() => auth.user?.name?.split(' ')[0] || 'Coder')

const loading = ref(true)
const progress = ref<any>(null)
const stats = ref<any>(null)
const currentLevel = ref<any>(null)

const currentLevelNumber = computed(() => currentLevel.value?.order || progress.value?.current_level_id || 1)
const currentLevelDisplay = computed(() => {
  return t('level_num', { num: currentLevelNumber.value }) || `Level ${currentLevelNumber.value}`
})

const currentLevelName = computed(() => {
  if (currentLevel.value?.name) return currentLevel.value.name
  return auth.ageGroup === 'teen' ? 'Level 1: How Programs Work' : 'Level 1: What Is Coding?'
})

onMounted(async () => {
  try {
    const { data } = await api.get('/progress')
    progress.value = data.progress
    stats.value = data.stats
    currentLevel.value = data.current_level
  } catch (e) {
    console.error("Could not fetch progress", e)
  } finally {
    loading.value = false
  }
})
</script>

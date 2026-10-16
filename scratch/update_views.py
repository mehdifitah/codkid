with open('frontend/src/views/LoginView.vue', 'r', encoding='utf-8') as f:
    c = f.read()

old_login = """    if (auth.user?.role === 'admin') {
      router.push('/admin/dashboard')
    } else if (auth.user?.role === 'teacher') {
      router.push('/teacher/dashboard')
    } else {
      router.push('/dashboard')
    }"""

new_login = """    if (auth.user?.role === 'admin') {
      router.push('/admin/dashboard')
    } else {
      router.push('/dashboard')
    }"""

c = c.replace(old_login, new_login)
with open('frontend/src/views/LoginView.vue', 'w', encoding='utf-8') as f:
    f.write(c)

with open('frontend/src/views/RegisterView.vue', 'r', encoding='utf-8') as f:
    c2 = f.read()

old_reg = """    if (auth.user?.role === 'admin') {
      router.push('/admin/dashboard')
    } else if (auth.user?.role === 'teacher') {
      router.push('/teacher/dashboard')
    } else {
      router.push('/dashboard')
    }"""

new_reg = """    router.push('/dashboard')"""

c2 = c2.replace(old_reg, new_reg)
with open('frontend/src/views/RegisterView.vue', 'w', encoding='utf-8') as f:
    f.write(c2)

print('Updated successfully')

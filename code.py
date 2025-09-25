momo = []
momo.append('Step 1')
momo.append('Step 2')
momo.append('Step 3')
print('momo after 3 steps', momo)
momo.pop()
print('steps left after popping steps 3', momo)

ur = []
ur.append('Note1')
ur.append('Note2')
ur.append('Note3')
print('Ur notes', ur)
ur.pop()
ur.pop()
ur_top =  'empty' if len(ur) == 0 else ur[-1]
print('ur after popping 2 notes top is', ur_top)




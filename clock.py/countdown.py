import time
def countdown(usertime):
    mins,sec = divmod(usertime,60)
    print('{:02d} :{:02d}'.format(mins,sec))
    usertime  =usertime-1
usertime=int(input('enter second:'))

countdown(usertime)
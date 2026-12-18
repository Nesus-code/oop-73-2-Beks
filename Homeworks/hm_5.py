class User:
    def __init__(self, name, role):
        self.name = name
        self.role = role
def is_admin(func):
    def wrapper(user, *args, **kwargs):
        if user.role == 'admin':
            return func(user, *args, **kwargs)
        print('У вас нет доступа')
    return wrapper
@is_admin
def delete_video(user):
    print('Видео удалено')
admin = User('Ardager', 'admin')
user = User('Bek', 'user')
delete_video(admin)
delete_video(user)

#2 задание

import time
def timer(func):
    def wrapper(*args,**kwargs):
        start = time.time()
        result = func(*args,**kwargs)
        elapsed = time.time()-start
        print(f'Время выполнения: {elapsed:.1f} секунд')
        return result
    return wrapper
@timer
def download_video():
    time.sleep(2)
    print('Видео загружено')
download_video()
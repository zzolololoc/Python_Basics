# TODO здесь писать код

user_permissions = ['admin']

def check_permission(required):
    def decorator(func):
        def wrapper():
            if required in user_permissions:
                func()
            else:
                raise PermissionError("Ошибка прав доступа!")
        return wrapper
    return decorator

@check_permission('admin')
def delete_site():
    print('Удаляем сайт')

@check_permission('user_1')
def add_comment():
    print('Добавляем комментарий')

delete_site()
add_comment()

# TODO здесь писать код
routes = {}

def callback(path):
    def decorator(func):
        routes[path] = func
        return func
    return decorator

class App:
    def get(self, path):
        return routes.get(path)
        # вернуть routes.get(path)

@callback('//')
def example():
    print('Пример функции, которая возвращает ответ сервера')
    return 'OK'

app = App()

route = app.get('//')
if route:
    response = route()
    print('Ответ:', response)
else:
    print('Такого пути нет')
import json
from copy import deepcopy
site = {
    'html': {
        'head': {
            'title': 'Куплю/продам {default} недорого'
        },
        'body': {
            'h2': 'У нас самая низкая цена на {default}',
            'div': 'Купить',
            'p': 'продать'
        }
    }
}

# TODO здесь писать код

def update_site(data, name_goods):
    trigger = "default"
    for key, value in data.items():
        if isinstance(value, dict):
            update_site(value, name_goods)
        elif isinstance(value, str):
            if trigger in value:
                data[key] = value.format(default=name_product)
    return data

site_list = {}


count_site = int(input("сколько сайтов?: "))
for i in range(count_site):
    new_site = deepcopy(site)
    name_product = input("\nВведите название продукта для нового сайта: ")
    update_site(new_site, name_product)
    site_list.update({name_product:new_site})
    for key, value in site_list.items():
        print(f"Сайт для {key}:"
              f"\nsite = {json.dumps(value, ensure_ascii=False, indent=4)}")

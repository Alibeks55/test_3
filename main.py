# Извините, я не смог добавить возможность отмечать товары как купленные (чекбокс),
# потому что на уроке объяснение оборвалось из-за света,
# и сегодня я не полностью понял тему, так как вы уже начали материал дальше того места, где я остановился.

import flet as ft

def main(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.LIGHT

    product_column = ft.Column()  
    product_text = ft.Text("Список товаров:")  

   
    def add_product(_):
        product = product_input.value.strip()
        product_input.value = ""
        if product:
            product_text.value += "\n" + product

            def delete_item(_):
                product_column.controls.remove(row)
                lines = product_text.value.split("\n")
                lines.remove(product)
                product_text.value = "\n".join(lines)
                page.update()

            delete_button.on_click = delete_item

            row = ft.Row([delete_button])
            product_column.controls.append(row)
            page.update()

   
    product_input = ft.TextField(label="Введите товар", expand=True)
    add_button = ft.IconButton(icon=ft.Icons.ADD, on_click=add_product)
    delete_button = ft.IconButton(icon=ft.Icons.DELETE)

    
    page.add(              
        ft.Row([product_input, add_button]),
        product_column,product_text              
    )

ft.app(target=main)




import flet as ft

def main(page: ft.Page):
    page.title = 'TEST1'
    page.theme_mode = ft.ThemeMode.LIGHT
    text_hello = ft.Text(value='Hello world')
    
    greeting_history = []
    history_text = ft.Text('История приветствий:')

    favorite_names = []
    favorite_text = ft.Text('Избранные имена')
    last_name = []
 
    
    def text_name(_):
        # print(name_input.label)
        name = name_input.value.strip()

        if name:
            text_hello.color = None
            text_hello.value = f'Hello {name}'
            name_input.value = None

            greeting_history.append(name)
            print(greeting_history)
            greeting_history[:] = greeting_history[-5:]
            history_text.value = f'История приветствий:\n'+',\n'.join(greeting_history)

            last_name.clear()
            last_name.append(name)

        else:
            text_hello.value = "Введите имя!"
            text_hello.color = ft.Colors.RED

    def add_favorites(_):
        if last_name and last_name[0] not in favorite_names:
            favorite_names.append(last_name[0])
            favorite_text.value = ' Избранные имена:\n'+',\n'.join(favorite_names)

    
    favorite_button = ft.ElevatedButton('В избранное', on_click=add_favorites)

    

    elevated_button = ft.ElevatedButton('send', on_click=text_name, icon=ft.Icons.SEARCH, color=ft.Colors.RED, icon_color=ft.Colors.BLACK)

    name_input = ft.TextField(label='Введите что-нибудь', on_submit=text_name)

    def thememode(_):
        if page.theme_mode == ft.ThemeMode.DARK:
            page.theme_mode = ft.ThemeMode.LIGHT
        else: page.theme_mode = ft.ThemeMode.DARK


    thememode_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_7, on_click=thememode)

    def clear_history(_):
        print(greeting_history)
        greeting_history.clear()
        print(greeting_history)
        history_text.value = 'История приветствий:'

    clear_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history)

    main_object = ft.Row([name_input, favorite_button, elevated_button, thememode_button, clear_button])

    # добавление на страницу
    page.add(text_hello,main_object, history_text, favorite_text)



ft.app(target=main)
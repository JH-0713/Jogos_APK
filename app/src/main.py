import asyncio
from random import randint
import flet as ft
from flet import ThemeMode, Text, TextField, OutlinedButton, Column, CrossAxisAlignment, Container, Colors, FontWeight, \
    ElevatedButton, FilledButton, FilledTonalButton, View, Image, Size, Icon, control, Alignment, Row, \
    RoundedRectangleBorder, Margin, Padding, NavigationBar, NavigationBarDestination, TextAlign, ListView
from flet.controls.material.icons import Icons

d_A1 = {
    "tema": "Animal",
    "palavras": [
        "Leão", "Tigre", "Elefante", "Girafa", "Zebra", "Cavalo", "Vaca", "Boi", "Ovelha", "Cabra",
        "Cachorro", "Gato", "Coelho", "Rato", "Camundongo", "Morcego", "Urso", "Lobo", "Raposa", "Hiena",
        "Onça", "Leopardo", "Guepardo", "Canguru", "Coala", "Diabo-da-tasmânia", "Ornitorrinco", "Panda",
        "Búfalo", "Rinoceronte", "Hipopótamo", "Doninha", "Furão", "Texugo", "Esquilo", "Castor",
        "Marmota", "Chimpanzé", "Gorila", "Orangotango", "Macaco", "Lêmure", "Anta", "Tatu", "Tamanduá",
        "Preguiça", "Foca", "Leão-marinho", "Morsa", "Baleia", "Golfinho", "Tubarão", "Polvo", "Lula",
        "Caranguejo", "Lagosta", "Camarão", "Água-viva", "Estrela-do-mar", "Cavalo-marinho", "Pinguim",
        "Águia", "Falcão", "Coruja", "Papagaio", "Arara", "Tucano", "Pardal", "Pombo", "Flamingo",
        "Garça", "Cisne", "Galo", "Galinha", "Peru", "Codorna", "Jacaré", "Crocodilo", "Lagarto",
        "Camaleão", "Iguana", "Cobra", "Salamandra", "Sapo", "Rã", "Perereca", "Peixe-palhaço",
        "Tilápia", "Salmão", "Atum", "Sardinha", "Bicho-preguiça", "Besouro", "Borboleta", "Mariposa",
        "Formiga", "Abelha", "Vespa", "Gafanhoto", "Axolote"
    ]
}

d_C1 = {
    "tema": "Comida",
    "palavras": [
        "Arroz", "Feijão", "Macarrão", "Lasanha", "Pizza", "Hambúrguer", "Cachorro-quente", "Sushi",
        "Sashimi", "Temaki", "Yakissoba", "Risoto", "Nhoque", "Ravioli", "Panqueca", "Omelete",
        "Salada", "Salada Caesar", "Frango grelhado", "Frango frito", "Carne assada", "Bife acebolado",
        "Costela", "Linguiça", "Peixe frito", "Peixe assado", "Camarão empanado", "Moqueca",
        "Feijoada", "Churrasco", "Escondidinho", "Strogonoff", "Purê de batata", "Batata frita",
        "Batata assada", "Farofa", "Cuscuz", "Tapioca", "Pão francês", "Pão de queijo",
        "Croissant", "Sanduíche", "Torrada", "Bolo de chocolate", "Bolo de cenoura", "Cupcake",
        "Brownie", "Brigadeiro", "Beijinho", "Quindim", "Pudim", "Gelatina", "Sorvete",
        "Açaí na tigela", "Milk-shake", "Iogurte", "Queijo", "Presunto", "Mortadela",
        "Salame", "Pastel", "Coxinha", "Kibe", "Empada", "Empadão", "Esfiha",
        "Torta salgada", "Torta doce", "Maçã", "Banana", "Laranja", "Uva",
        "Manga", "Abacaxi", "Melancia", "Melão", "Morango", "Pera",
        "Ameixa", "Pêssego", "Kiwi", "Maracujá", "Acerola", "Goiaba",
        "Chocolate", "Bala", "Chiclete", "Doce de leite", "Rapadura",
        "Canjica", "Arroz doce", "Mingau", "Sopa", "Caldo verde",
        "Feijão tropeiro", "Virado à paulista", "Dobradinha", "Polenta", "Lamen", "Taco"
    ]
}

d_P1 = {
    "tema": "Pais",
    "palavras": [
        "Brasil", "Argentina", "Chile", "Uruguai", "Paraguai", "Bolívia", "Peru", "Colômbia", "Venezuela", "Equador",
        "Guiana", "Suriname", "México", "Estados Unidos", "Canadá", "Cuba", "Jamaica", "Haiti", "República Dominicana",
        "Panamá",
        "Costa Rica", "Nicarágua", "Honduras", "El Salvador", "Guatemala",
        "Portugal", "Espanha", "França", "Alemanha", "Itália", "Reino Unido", "Irlanda", "Holanda", "Bélgica", "Suíça",
        "Áustria", "Polônia", "República Tcheca", "Eslováquia", "Hungria", "Romênia", "Bulgária", "Grécia", "Noruega",
        "Suécia",
        "Finlândia", "Dinamarca", "Islândia", "Rússia", "Ucrânia",
        "China", "Japão", "Coreia do Sul", "Coreia do Norte", "Índia", "Paquistão", "Bangladesh", "Sri Lanka", "Nepal",
        "Afeganistão",
        "Tailândia", "Vietnã", "Malásia", "Singapura", "Indonésia", "Filipinas",
        "Austrália", "Nova Zelândia",
        "África do Sul", "Egito", "Nigéria", "Quênia", "Etiópia", "Marrocos", "Argélia", "Tunísia", "Gana", "Camarões",
        "Arábia Saudita", "Emirados Árabes Unidos", "Israel", "Turquia", "Irã", "Iraque", "Síria", "Jordânia", "Líbano",
        "Catar",
        "Kuwait", "Omã", "Iêmen", "Mongólia",
        "Cazaquistão", "Uzbequistão", "Turcomenistão", "Quirguistão", "Tajiquistão", "Angola", "Sérvia", "Andorra"
    ]
}

d_O1 = {
    "tema": "Objeto",
    "palavras": [
        "Mesa", "Cadeira", "Sofá", "Cama", "Armário", "Estante", "Escrivaninha", "Banco", "Poltrona", "Criado-mudo",
        "Geladeira", "Fogão", "Micro-ondas", "Liquidificador", "Batedeira", "Torradeira", "Cafeteira", "Panela",
        "Frigideira", "Chaleira",
        "Prato", "Copo", "Taça", "Talher", "Garfo", "Faca", "Colher", "Bandeja", "Jarra", "Garrafa",
        "Lápis", "Caneta", "Borracha", "Apontador", "Caderno", "Livro", "Agenda", "Marcador", "Régua", "Estojo",
        "Mochila", "Bolsa", "Carteira", "Chave", "Fechadura", "Cadeado", "Relógio", "Óculos", "Espelho", "Pente",
        "Escova", "Secador", "Toalha", "Sabonete", "Shampoo", "Condicionador", "Perfume", "Desodorante", "Barbeador",
        "Esponja",
        "Vassoura", "Rodo", "Balde", "Pá", "Aspirador", "Pano", "Detergente", "Sabão", "Lixeira", "Cesto",
        "Televisão", "Controle", "Computador", "Notebook", "Teclado", "Mouse", "Monitor", "Impressora", "Tablet",
        "Celular",
        "Carregador", "Fone de ouvido", "Caixa de som", "Câmera", "Tripé", "Drone", "Pendrive", "HD", "Roteador",
        "Modem",
        "Ventilador", "Ar-condicionado", "Aquecedor", "Lâmpada", "Abajur", "Lanterna", "Interruptor", "Tomada",
        "Extensão",
        "Bateria"
    ]
}

l_jogo = []
jogo_p = []


def main(page: ft.Page):
    # configurações
    page.title = "Forca APK"
    page.theme_mode = ThemeMode.LIGHT  # ThemeMode.LIGHT ou DARK
    page.window.width = 400
    page.window.height = 750

    # page.expand = True
    # page.padding = 0
    # page.spacing = 0

    # Funções
    # Navegar
    def navigation(route):
        asyncio.create_task(
            page.push_route(route)
        )

    def voltar():
        jogo_p.clear()
        l_jogo.clear()
        navigation('/')

    def navegar_a():
        global t1, jogo_p
        t1 = selecionar_tema("animal")
        jogo_p.append(t1)

        navigation('/animal')

    def selecionar_tema(tema):
        tema = tema.upper()
        if tema == "ANIMAL":
            p1 = randint(1, 100) - 1
            return {
                "tema": d_A1['tema'],
                "palavra": d_A1['palavras'][p1],
                "listagem": list(d_A1['palavras'][p1])
            }
        elif tema == "COMIDA":
            p1 = randint(1, 100) - 1
            return {
                "tema": d_C1['tema'],
                "palavra": d_C1['palavras'][p1],
                "listagem": list(d_C1['palavras'][p1])
            }
        elif tema == "PAIS":
            p1 = randint(1, 100) - 1
            return {
                "tema": d_P1['tema'],
                "palavra": d_P1['palavras'][p1],
                "listagem": list(d_P1['palavras'][p1])
            }
        elif tema == "OBJETO":
            p1 = randint(1, 100) - 1
            return {
                "tema": d_O1['tema'],
                "palavra": d_O1['palavras'][p1],
                "listagem": list(d_O1['palavras'][p1])
            }

    def corrigir(c1):
        c2 = c1.lower()

        if c2 in "áàãâ":
            return "a"
        if c2 in "éê":
            return "e"
        if c2 == "í":
            return "i"
        if c2 in "óôõ":
            return "o"
        if c2 == "ú":
            return "u"
        if c2 == "ç":
            return "c"

        return c2

    def montar_lista_tema():
        list_view.controls.clear()

        temas = jogo_p[:]
        print('temas', temas)
        for e, i in enumerate(temas):
            if i['listagem'][e] == '-':
                l_jogo.append('-')
            elif i['listagem'][e] == ' ':
                l_jogo.append('-')
            else:
                l_jogo.append('__')

        print('l_jogo', l_jogo)

        for i in l_jogo:
            return

    def valor_lista_temas():
        list_view.controls.clear()

        vitoria = False

        lp1 = input_letra.value
        letra_1 = corrigir(lp1)

        temas = jogo_p[:]
        for i in temas:
            for e, i1 in enumerate(i['listagem']):
                if corrigir(i['listagem'][e]) == letra_1:
                    l_jogo[e] = i['listagem'][e]
                    print('e', {e})
                    vitoria = True

        if vitoria == False:
            print('False')

        if vitoria == True:
            print('True')

    # Gerenciar as telas(routes)
    def route_change():
        page.views.clear()
        page.views.append(
            View(
                route="/",
                scroll=ft.ScrollMode.ALWAYS,
                navigation_bar=ft.NavigationBar(
                    destinations=[
                        ft.NavigationBarDestination(icon=ft.Icons.EXPLORE, label="Explore"),
                        ft.NavigationBarDestination(icon=ft.Icons.COMMUTE, label="Commute"),
                        ft.NavigationBarDestination(
                            icon=ft.Icons.BOOKMARK_BORDER,
                            selected_icon=ft.Icons.BOOKMARK,
                            label="Explore",
                        ),
                    ],
                ),
                controls=[
                    # Barra inicial
                    ft.AppBar(
                        title=Container(
                            Row([
                                ft.Icon(Icons.ACCOUNT_TREE_OUTLINED, color=ft.Colors.BROWN),
                                Text("FORCA", size=30, weight=FontWeight.BOLD)
                            ])
                        ),
                        leading_width=145,
                        title_spacing=110,
                        toolbar_height=45,
                    ),
                    Container(
                        Column(
                            spacing=15,
                            controls=[
                                Container(
                                    Column(
                                        spacing=1,
                                        controls=[
                                            Text('Temas', size=22, weight=FontWeight.BOLD),
                                            Text('Escolha alguma categoria para jogar:', size=15,
                                                 weight=FontWeight.W_400),
                                        ]
                                    )

                                ),

                                Container(
                                    bgcolor="#FFFFFF",  #
                                    width=(page.window.width * 42 / 100),
                                    border_radius=ft.BorderRadius.all(10),
                                    padding=ft.Padding.all(10),
                                    content=Column(
                                        spacing=8,
                                        controls=[
                                            Container(
                                                content=ft.Image(src="/elephant.png", width=25, height=25),
                                                bgcolor="#EFF4FF",
                                                alignment=ft.Alignment.CENTER,
                                                height=50,
                                                width=50,
                                                border_radius=ft.BorderRadius.all(10),
                                            ),
                                            Container(
                                                margin=ft.Margin.all(0),
                                                padding=ft.Padding.all(0),
                                                content=Text('Animal', size=18, weight=ft.FontWeight.BOLD),
                                            ),


                                            Row(
                                                spacing=2,
                                                controls=[
                                                    Text('12', color="#493EE5", size=18,
                                                         weight=ft.FontWeight.BOLD),
                                                    Text('/100', size=15),
                                                ]
                                            ),
                                            ft.ProgressBar(color="#493EE5", bgcolor="#eeeeee",
                                                           value=0.12, width=150,height=5, border_radius=5),

                                            ft.Button(
                                                Text('Jogar →', color="#493EE5", weight=ft.FontWeight.BOLD,
                                                     align=ft.Alignment.CENTER),
                                                width=150,
                                                height=32,
                                                bgcolor="#DCE9FF",
                                                on_click=lambda _: navegar_a(),
                                                style=ft.ButtonStyle(
                                                    shape=RoundedRectangleBorder(radius=8)
                                                )
                                            ),
                                        ]
                                    )
                                ),
                                ft.Button(
                                    Text('Comida', color=ft.Colors.GREEN_600),
                                    width=450,
                                    height=95,
                                    icon=ft.Icon(ft.Icons.DINING, color=ft.Colors.GREEN_800),
                                    bgcolor=ft.Colors.GREEN_ACCENT_100,
                                    style=ft.ButtonStyle(
                                        shape=RoundedRectangleBorder(radius=15)
                                    )
                                ),
                                ft.Button(
                                    Text('Pais', color=ft.Colors.YELLOW_800),
                                    width=450,
                                    height=95,
                                    icon=ft.Icon(ft.Icons.PUBLIC, color=ft.Colors.YELLOW_800),
                                    bgcolor=ft.Colors.YELLOW_ACCENT_100,
                                    style=ft.ButtonStyle(
                                        shape=RoundedRectangleBorder(radius=15)
                                    )
                                ),
                                ft.Button(
                                    Text('Objeto', color=ft.Colors.BLUE_800),
                                    width=450,
                                    height=95,
                                    icon=ft.Icon(ft.Icons.ALL_INBOX, color=ft.Colors.BLUE_800),
                                    bgcolor=ft.Colors.BLUE_ACCENT_100,
                                    style=ft.ButtonStyle(
                                        shape=RoundedRectangleBorder(radius=15)
                                    )
                                ),
                            ]
                        ),
                    ),

                ]
            ),

        ),

        if page.route == "/animal":
            if len(jogo_p) == 1:
                animal = jogo_p[0]
                print(f'animal: {animal}')
                list_animal = animal['listagem']
                for e, i in enumerate(list_animal):
                    if list_animal[e] == '-':
                        l_jogo.append('-')
                    elif list_animal[e] == ' ':
                        l_jogo.append('-')
                    else:
                        l_jogo.append('__')
                print(f'listado: {l_jogo}')
            else:
                navigation('/')

            montar_lista_tema()

            """
            pa1 > palavra listada
            pa_jogo > palavra listada escondida
            l1 > letra escondida
            """
            page.views.append(
                View(
                    route="/animal",
                    scroll=ft.ScrollMode.ALWAYS,
                    controls=[
                        ft.Button(
                            'Voltar',
                            on_click=lambda _: voltar(),
                        ),
                        Text([i for i in l_jogo]),
                        list_view,
                        input_letra,
                        txt_letra,
                    ],
                    spacing=15,
                ),

            )

    # Voltar

    async def view_pop(e):
        if e.view is not None:
            page.views.remove(e.view)
            top_view = page.views[-1]
            await page.push_route("/pagina_inicial")

    # Componentes
    list_view = ListView(width=255, height=150)

    input_letra = ft.TextField(
        label=Text('Digite uma Letra', color=Colors.BLACK),
        prefix_icon=ft.Icon(ft.Icons.SEARCH, color=Colors.BLACK),
        border_color=Colors.BLACK,
        focused_border_color=Colors.BLACK,
        color=Colors.BLACK,
        on_submit=lambda _: valor_lista_temas(),
    )

    txt_letra = ft.Text()

    # Eventos
    page.on_route_change = route_change
    page.on_view_pop = view_pop

    route_change()


ft.run(main)

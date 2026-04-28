import asyncio
from random import randint
import flet as ft
from flet import ThemeMode, Text, TextField, OutlinedButton, Column, CrossAxisAlignment, Container, Colors, FontWeight, \
    ElevatedButton, FilledButton, FilledTonalButton, View, Image, Size, Icon, control, Alignment, Row, \
    RoundedRectangleBorder, Margin, Padding, MainAxisAlignment, Button
from flet.controls.border_radius import horizontal
from flet.controls.material.icons import Icons


def main(page: ft.Page):
    page.title = "Jogo da Forca"
    page.theme_mode = ThemeMode.LIGHT  # ThemeMode.LIGHT ou DARK
    page.window.width = 400
    page.window.height = 750


    # Listas
    l_jogo = []

    temas = ['Animal', 'Comida', 'Pais', 'Objeto']
    p_animal = [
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
        "Formiga", "Abelha", "Vespa", "Gafanhoto"
    ]
    p_comida = [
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
        "Feijão tropeiro", "Virado à paulista", "Dobradinha", "Polenta"
    ]
    p_paises = [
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
        "Cazaquistão", "Uzbequistão", "Turcomenistão", "Quirguistão", "Tajiquistão"
    ]
    p_objeto = [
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
    l_c1 = []

    # Funções
    def contar():
        if c_e1 == 1:
            return "forca/forca1fr.png"
        elif c_e1 == 2:
            return "forca/forca2fr.png"
        elif c_e1 == 3:
            return "forca/forca3fr.png"
        elif c_e1 == 4:
            return "forca/forca4fr.png"
        elif c_e1 == 5:
            return "forca/forca5fr.png"
        elif c_e1 == 6:
            return "forca/forca6fr.png"
        elif c_e1 == 7:
            return "forca/forca7fr.png"
        elif c_e1 == 8:
            return "forca/forca8fr.png"
        elif c_e1 == 9:
            return "forca/forcaGOfr.png"

    def selecionar_tema(nt1):
        t1 = temas[nt1]
        tema1 = t1.upper()
        print(tema1)
        if tema1 == "ANIMAL":
            p1 = randint(1, 100) - 1
            return t1, p_animal[p1]
        elif tema1 == "COMIDA":
            p1 = randint(1, 96) - 1
            return t1, p_comida[p1]
        elif tema1 == "PAIS":
            p1 = randint(1, 99) - 1
            return t1, p_paises[p1]
        elif tema1 == "OBJETO":
            p1 = randint(1, 98) - 1
            return t1, p_objeto[p1]

    def corrigir(c1):
        cara1 = c1.lower()

        if cara1 in "áàãâ":
            return "a"
        if cara1 in "éê":
            return "e"
        if cara1 == "í":
            return "i"
        if cara1 in "óôõ":
            return "o"
        if cara1 == "ú":
            return "u"
        if cara1 == "ç":
            return "c"

        return cara1

    def atualizar_jogo(pa1,lp1,lj1):
        vitoria = False
        letra_1 = corrigir(str(lp1))
        for i in range(len(pa1)):
            if corrigir(pa1[i]) == letra_1:
                lj1[i] = pa1[i]
                vitoria = True
        print(f'v1: {vitoria}')
        return vitoria

    def verificar(p1):
        if input_work.value in l_c1:
            text_e1.value = 'Letra já selecionada'
        else:
            print(f'p1: {p1} in1:{input_work.value}')
            if atualizar_jogo(p1,input_work.value,l_jogo):
                if input_work.value in l_c1:
                    text_e1.value = 'Letra já selecionada'
                else:
                    l_c1.append(input_work.value)
            else:
                if input_work.value in l_c1:
                    text_e1.value = 'Letra já selecionada'
                else:
                    l_c1.append(input_work.value)

    def navigation(route):
        asyncio.create_task(
            page.push_route(route)
        )

    def route_change():
        page.views.clear()
        page.views.append(
            View(
                route="/",
                scroll=ft.ScrollMode.ALWAYS,
                spacing=35,
                controls=[
                    # Barra inicial
                    ft.AppBar(
                        title=Text(
                            "FORCA",
                            color="#826F4D",
                            size=32,
                            weight=FontWeight.BOLD
                        ),
                        leading_width=50,
                        title_spacing=10,
                        toolbar_height=45,
                        center_title=True
                    ),
                    Container(
                        content=Column(
                            spacing=50,
                            controls=[
                                Container(
                                    width=400,
                                    height=400,
                                    content=Column(
                                        spacing=15,
                                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                        controls=[
                                            Text(
                                                'Escolha seu um Tema para a Forca:',
                                                size=22,
                                                weight=FontWeight.BOLD,
                                                margin=Margin.only(left=8)
                                            ),

                                            ElevatedButton(
                                                Text(
                                                    'Animais',
                                                    color=Colors.RED,
                                                    weight=FontWeight.BOLD,
                                                ),
                                                on_click=lambda: navigation('/animal'),
                                                width=300,
                                                height=55,
                                                bgcolor="#FFB196",
                                                style=ft.ButtonStyle(shape=RoundedRectangleBorder(radius=15))
                                            ),
                                            ElevatedButton(
                                                Text(
                                                    'Comidas',
                                                    color=Colors.GREEN,
                                                    weight=FontWeight.BOLD,
                                                ),
                                                width=300,
                                                height=55,
                                                bgcolor="#AAFCA7",
                                                style=ft.ButtonStyle(shape=RoundedRectangleBorder(radius=15))
                                            ),
                                            ElevatedButton(
                                                Text(
                                                    'Paises',
                                                    color="#C0C700",
                                                    weight=FontWeight.BOLD,
                                                ),
                                                width=300,
                                                height=55,
                                                bgcolor="#FCF886",
                                                style=ft.ButtonStyle(shape=RoundedRectangleBorder(radius=15))
                                            ),
                                            ElevatedButton(
                                                Text(
                                                    'Objetos',
                                                    color=Colors.BLUE,
                                                    weight=FontWeight.BOLD,
                                                ),
                                                width=300,
                                                height=55,
                                                bgcolor="#A2E5F7",
                                                style=ft.ButtonStyle(shape=RoundedRectangleBorder(radius=15))
                                            ),
                                        ]
                                    ),
                                )
                            ]
                        ),
                    )
                ]
            ),
        )
        if page.route == "/animal":
            te1, pal1 = selecionar_tema(0)
            print(f'tema: {te1} palavra: {pal1}')
            l_pa = list(pal1)
            print(f'lista_palavra: {l_pa}')
            if len(l_jogo) == 0:
                for i in range(len(l_pa)):
                    if l_pa[i] == '-':
                        l_jogo.append('- ')
                    elif l_pa[i] == ' ':
                        l_jogo.append('- ')
                    else:
                        l_jogo.append('__ ')
                print(f'jogo: {l_jogo}')
            else:
                pass

            page.views.append(
                View(
                    route="/animal",
                    scroll=ft.ScrollMode.ALWAYS,
                    spacing=25,
                    controls=[
                        Container(
                            width=400,
                            height=45,
                            alignment=ft.Alignment.CENTER,
                            content=Row(
                                alignment=ft.MainAxisAlignment.CENTER,
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                controls=[
                                    Text(
                                        "Tema:",
                                        size=30,
                                        weight=FontWeight.BOLD,
                                    ),
                                    Text(
                                        "Animal",
                                        color=Colors.RED,
                                        size=30,
                                        weight=FontWeight.BOLD,
                                    ),
                                ]
                            )
                        ),

                        Container(
                            Column(
                                spacing=1,
                                scroll=ft.ScrollMode.ALWAYS,
                                controls=[
                                    ft.Container(
                                        width=350,
                                        height=225,
                                        border_radius=ft.border_radius.all(20),
                                        clip_behavior=ft.ClipBehavior.HARD_EDGE,
                                        content=ft.Image(
                                            src=contar(),
                                        )
                                    ),
                                    Container(
                                        alignment=ft.Alignment.CENTER,
                                        content=Row(
                                            wrap=True,
                                            spacing=5,
                                            alignment=ft.MainAxisAlignment.CENTER,
                                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                            controls=[
                                                Text(i, size=23, weight=FontWeight.BOLD) for i in l_jogo
                                            ],
                                        )
                                    ),
                                ],
                            ),
                        ),
                        Container(
                            alignment=ft.Alignment.CENTER,
                            content=Column(
                                controls=[
                                    input_work,
                                    OutlinedButton('Salvar', on_click=lambda: verificar(pal1))
                                ]
                            ),
                        )
                    ],

                ),

            ),

    async def view_pop(e):
        if e.view is not None:
            page.views.remove(e.view)
            top_view = page.views[-1]
            await page.push_route(top_view.route)

    # Componentes:
    c_e1 = 1
    text_e1 = Text()

    input_work = TextField(label='Digite uma letra:')

    page.on_route_change = route_change
    page.on_view_pop = view_pop

    route_change()

ft.run(main)

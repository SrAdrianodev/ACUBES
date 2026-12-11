
import flet as ft
from datetime import datetime


COR_FUNDO_JANELA = "#FFFFFF"
COR_SUPERFICIE = "#FFFFFF"
COR_TEXTO_PRINCIPAL = "#252525"
COR_DESTAQUE = "#D52D83"
COR_DESTAQUE_CLARO = "#FCE8F2"
COR_AZUL = "#4B9FE8"
COR_AZUL_CLARO = "#EAF5FF"
COR_VERDE = "#36A875"
COR_VERDE_CLARO = "#E7F6EE"
COR_AMARELO = "#F2C94C"
COR_AMARELO_CLARO = "#FFF7D9"
COR_LARANJA = "#F2994A"
COR_LARANJA_CLARO = "#FFF0E1"
COR_BORDA = "#E8E8ED"
COR_TEXTO_SECUNDARIO = "#777783"
COR_SOMBRA = "#12000000"


IMAGENS_CATEGORIAS = {
    "2x2": "https://elking.com.br/wp-content/uploads/2024/08/Cubo-magico-2x2-1.png.webp",
    "3x3": "https://down-br.img.susercontent.com/file/br-11134207-7r98o-mawa3isj7e6n96",
    "4x4": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTuBF2e9mUofsTvcZhQlM4JPaD1DCINZLFanR32Qf4WnIclIA66E4VjhztL&s=10",
    "5x5": "https://cdn.awsli.com.br/285/285859/produto/314885051/sengso-5x5-metallic-1-9yd5ky0vfp.jpg",
    "6x6": "https://http2.mlstatic.com/D_NQ_NP_795602-CBT109160902241_032026-O.webp",
    "7x7": "https://bumerangbrinquedos.vteximg.com.br/arquivos/ids/230519/MF8864-CUBO-MAGICO-7X7-COLOR-S-ADES.jpg?v=637781284024200000",
    "PYRAMINX": "https://mastercubestore.com/5420-large_default/fanxin-master-pyraminx-4x4-stickerless-.jpg",
    "MEGAMINX": "https://http2.mlstatic.com/D_NQ_NP_986409-MLA110061420127_042026-O.webp",
    "SKEWB": "https://http2.mlstatic.com/D_NQ_NP_721619-MLB96894896066_112025-O-cubo-magico-profissional-3x3x3-skewb-qicheng-qiyi-stickerles.webp",
    "SQUARE-1": "https://m.media-amazon.com/images/I/61XDZmDATcL._AC_UF894,1000_QL80_FMwebp_.jpg",
    "KITS": "https://encrypted-tbn3.gstatic.com/shopping?q=tbn:ANd9GcS38Dcrtbn8fGKoBB29v4ijHXcUWuz2HCRHEfX4UanA4_VLWLZ_ZYOnsavQG_v41it018FqdNWstX-XT1neVBbzGi1dSKcU-g",
}


IMAGENS_ACESSORIOS = {
    "Timer Profissional": "https://down-br.img.susercontent.com/file/56192b2cb810ab2d2011bcfc51549706@resize_w1080_nl.webp",
    "Tapete para Cubo": "https://http2.mlstatic.com/D_NQ_NP_760369-MLB26095172758_092017-O-tapete-yuxin-para-cronometro-cubo-magico-azul.webp",
    "Lubrificante para Cubos": "https://encrypted-tbn3.gstatic.com/shopping?q=tbn:ANd9GcSl8xMV5PhNA65burLXnpzQ8lwhU0e7GVEDXMJ6jKVYBq_vULFi6L-GrwOLVrg4Rt2wkZyaEjVLajh4XoeBy3UNqMsOa5jo-A",
    "Suporte para Cubo": "https://http2.mlstatic.com/D_NQ_NP_791865-MLA100115116007_122025-O.webp",
    "Bolsa para Cubos": "https://cdn.awsli.com.br/285/285859/produto/41109709/f148dfdb7b.jpg",
    "Display para Cubos": "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQF20kPbnlLemWXqcFID0hlWZtCj1_FoEkCSNONkFmAAgpsyUBbL9W-A3Q&s=10",
}


def criar_produtos(categoria, itens, imagens_individuais=None):
    lista = []
    for nome, preco in itens:
        imagem = (
            imagens_individuais.get(nome, "")
            if imagens_individuais is not None
            else IMAGENS_CATEGORIAS.get(categoria, "")
        )
        lista.append({
            "nome": nome,
            "preco": preco,
            "categoria": categoria,
            "imagem": imagem,
        })
    return lista


produtos = (
    criar_produtos("2x2", [
        ("Cubo 2x2 Básico", 29.90),
        ("Cubo 2x2 Profissional", 49.90),
        ("Cubo 2x2 Magnético", 69.90),
        ("Cubo 2x2 Sem Adesivos", 39.90),
        ("Cubo 2x2 Speed", 59.90),
        ("Cubo 2x2 Premium", 89.90),
    ])
    + criar_produtos("3x3", [
        ("Cubo 3x3 Básico", 19.90),
        ("Cubo 3x3 Profissional", 49.90),
        ("Cubo 3x3 Magnético", 89.90),
        ("Cubo 3x3 Stickerless", 59.90),
        ("Cubo 3x3 Speedcube", 79.90),
        ("Cubo 3x3 Premium", 129.90),
        ("Cubo 3x3 UV Coated", 149.90),
        ("Cubo 3x3 Ball Core", 189.90),
    ])
    + criar_produtos("4x4", [
        ("Cubo 4x4 Básico", 69.90),
        ("Cubo 4x4 Profissional", 99.90),
        ("Cubo 4x4 Magnético", 139.90),
        ("Cubo 4x4 Speed", 119.90),
        ("Cubo 4x4 Stickerless", 89.90),
        ("Cubo 4x4 Premium", 179.90),
    ])
    + criar_produtos("5x5", [
        ("Cubo 5x5 Básico", 89.90),
        ("Cubo 5x5 Profissional", 129.90),
        ("Cubo 5x5 Magnético", 169.90),
        ("Cubo 5x5 Speed", 149.90),
        ("Cubo 5x5 Stickerless", 119.90),
        ("Cubo 5x5 Premium", 199.90),
    ])
    + criar_produtos("6x6", [
        ("Cubo 6x6 Básico", 139.90),
        ("Cubo 6x6 Profissional", 179.90),
        ("Cubo 6x6 Magnético", 229.90),
        ("Cubo 6x6 Speed", 199.90),
        ("Cubo 6x6 Stickerless", 159.90),
        ("Cubo 6x6 Premium", 269.90),
    ])
    + criar_produtos("7x7", [
        ("Cubo 7x7 Básico", 169.90),
        ("Cubo 7x7 Profissional", 219.90),
        ("Cubo 7x7 Magnético", 279.90),
        ("Cubo 7x7 Speed", 249.90),
        ("Cubo 7x7 Stickerless", 199.90),
        ("Cubo 7x7 Premium", 329.90),
    ])
    + criar_produtos("PYRAMINX", [
        ("Pyraminx Básico", 39.90),
        ("Pyraminx Profissional", 69.90),
        ("Pyraminx Magnético", 99.90),
        ("Pyraminx Speed", 79.90),
        ("Pyraminx Stickerless", 59.90),
        ("Pyraminx Premium", 119.90),
    ])
    + criar_produtos("MEGAMINX", [
        ("Megaminx Básico", 79.90),
        ("Megaminx Profissional", 119.90),
        ("Megaminx Magnético", 159.90),
        ("Megaminx Speed", 139.90),
        ("Megaminx Stickerless", 99.90),
        ("Megaminx Premium", 199.90),
    ])
    + criar_produtos("SKEWB", [
        ("Skewb Básico", 39.90),
        ("Skewb Profissional", 69.90),
        ("Skewb Magnético", 99.90),
        ("Skewb Speed", 79.90),
        ("Skewb Stickerless", 59.90),
        ("Skewb Premium", 119.90),
    ])
    + criar_produtos("SQUARE-1", [
        ("Square-1 Básico", 69.90),
        ("Square-1 Profissional", 99.90),
        ("Square-1 Magnético", 139.90),
        ("Square-1 Speed", 119.90),
        ("Square-1 Stickerless", 89.90),
        ("Square-1 Premium", 169.90),
    ])
    + criar_produtos("ACESSÓRIOS", [
        ("Timer Profissional", 89.90),
        ("Tapete para Cubo", 39.90),
        ("Lubrificante para Cubos", 29.90),
        ("Suporte para Cubo", 19.90),
        ("Bolsa para Cubos", 49.90),
        ("Display para Cubos", 34.90),
    ], IMAGENS_ACESSORIOS)
    + criar_produtos("KITS", [
        ("Kit Iniciante 3x3", 69.90),
        ("Kit Speedcuber", 149.90),
        ("Kit Profissional", 229.90),
        ("Kit Colecionador", 299.90),
        ("Kit Cubos Variados", 189.90),
        ("Kit Completo", 399.90),
    ])
)


categorias = [
    "TODOS", "2x2", "3x3", "4x4", "5x5", "6x6", "7x7",
    "PYRAMINX", "MEGAMINX", "SKEWB", "SQUARE-1",
    "ACESSÓRIOS", "KITS",
]


def main(page: ft.Page):
    page.title = "ACUBES | Cubos Mágicos"
    page.bgcolor = COR_FUNDO_JANELA
    page.padding = 0
    page.theme_mode = ft.ThemeMode.LIGHT
    page.window.width = 1536
    page.window.height = 1000
    page.window.min_width = 900
    page.window.min_height = 650
    page.scroll = ft.ScrollMode.AUTO

    tela_atual = "inicio"
    categoria_ativa = "TODOS"
    selecionados = set()
    selecionados_carrinho = set()
    carrinho = set()
    historico = []

    area_conteudo = ft.Container(expand=True)

    busca = ft.TextField(
        hint_text="Buscar cubos, kits e acessórios...",
        height=48,
        text_size=14,
        bgcolor="#F8F8FA",
        border_color=COR_BORDA,
        focused_border_color=COR_DESTAQUE,
        border_width=1,
        border_radius=14,
        content_padding=ft.Padding.symmetric(horizontal=16, vertical=10),
        prefix_icon=ft.Icons.SEARCH,
        expand=True,
    )

    contador = ft.Text(
        "0",
        size=15,
        weight=ft.FontWeight.BOLD,
        color=COR_SUPERFICIE,
    )

    def moeda(valor):
        return (
            f"R$ {valor:,.2f}"
            .replace(",", "X")
            .replace(".", ",")
            .replace("X", ".")
        )

    def atualizar_contador():
        contador.value = str(len(carrinho))

    def mostrar_aviso(mensagem, cor=COR_DESTAQUE):
        page.show_dialog(
            ft.SnackBar(
                content=ft.Text(mensagem, text_align=ft.TextAlign.CENTER),
                bgcolor=cor,
            )
        )

    def voltar_inicio(e=None):
        abrir_tela("inicio")

    def abrir_tela(nome):
        nonlocal tela_atual
        tela_atual = nome
        atualizar_tela()

    def criar_cabecalho_interno(titulo, subtitulo=None):
        controles = [
            ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=10,
                controls=[
                    ft.IconButton(
                        icon=ft.Icons.ARROW_BACK_ROUNDED,
                        icon_color=COR_DESTAQUE,
                        bgcolor=COR_DESTAQUE_CLARO,
                        on_click=voltar_inicio,
                    ),
                    ft.Text(
                        titulo,
                        size=25,
                        weight=ft.FontWeight.BOLD,
                        color=COR_TEXTO_PRINCIPAL,
                    ),
                ],
            )
        ]
        if subtitulo:
            controles.append(
                ft.Text(
                    subtitulo,
                    size=13,
                    color=COR_TEXTO_SECUNDARIO,
                    text_align=ft.TextAlign.CENTER,
                )
            )
        return ft.Column(
            spacing=3,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=controles,
        )

    def selecionar_catalogo(produto, marcado):
        nome = produto["nome"]
        if marcado:
            selecionados.add(nome)
            if nome in carrinho:
                selecionados_carrinho.add(nome)
        else:
            selecionados.discard(nome)
            selecionados_carrinho.discard(nome)
        atualizar_tela()

    def selecionar_carrinho(produto, marcado):
        nome = produto["nome"]
        if marcado:
            selecionados_carrinho.add(nome)
            selecionados.add(nome)
        else:
            selecionados_carrinho.discard(nome)
            selecionados.discard(nome)
        atualizar_tela()

    def alternar_carrinho(produto):
        nome = produto["nome"]
        if nome in carrinho:
            carrinho.remove(nome)
            selecionados_carrinho.discard(nome)
        else:
            carrinho.add(nome)
            if nome in selecionados:
                selecionados_carrinho.add(nome)
        atualizar_tela()

    def remover_do_carrinho(produto):
        nome = produto["nome"]
        carrinho.discard(nome)
        selecionados_carrinho.discard(nome)
        atualizar_tela()

    def cor_categoria(categoria):
        paleta = {
            "2x2": COR_AZUL,
            "3x3": COR_DESTAQUE,
            "4x4": COR_VERDE,
            "5x5": COR_LARANJA,
            "6x6": COR_AZUL,
            "7x7": COR_AMARELO,
            "PYRAMINX": COR_DESTAQUE,
            "MEGAMINX": COR_VERDE,
            "SKEWB": COR_LARANJA,
            "SQUARE-1": COR_AZUL,
            "KITS": COR_AMARELO,
            "ACESSÓRIOS": COR_DESTAQUE,
        }
        return paleta.get(categoria, COR_DESTAQUE)

    def fundo_categoria(cor):
        return {
            COR_AZUL: COR_AZUL_CLARO,
            COR_VERDE: COR_VERDE_CLARO,
            COR_AMARELO: COR_AMARELO_CLARO,
            COR_LARANJA: COR_LARANJA_CLARO,
        }.get(cor, COR_DESTAQUE_CLARO)

    def criar_imagem_produto(produto):
        url = produto["imagem"]
        if url.startswith("http"):
            return ft.Image(
                src=url,
                width=150,
                height=118,
                fit=ft.BoxFit.CONTAIN,
                error_content=ft.Container(
                    width=110,
                    height=90,
                    bgcolor=COR_AZUL_CLARO,
                    border_radius=14,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Column(
                        spacing=4,
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(
                                ft.Icons.IMAGE_NOT_SUPPORTED_OUTLINED,
                                size=32,
                                color=COR_AZUL,
                            ),
                            ft.Text(
                                "ACUBES",
                                size=10,
                                weight=ft.FontWeight.BOLD,
                                color=COR_DESTAQUE,
                            ),
                        ],
                    ),
                ),
            )

        return ft.Container(
            width=150,
            height=118,
            bgcolor=COR_AZUL_CLARO,
            border_radius=14,
            alignment=ft.Alignment.CENTER,
            content=ft.Column(
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=5,
                controls=[
                    ft.Icon(
                        ft.Icons.IMAGE_OUTLINED,
                        size=34,
                        color=COR_AZUL,
                    ),
                    ft.Text(
                        "IMAGEM EM BREVE",
                        size=9,
                        weight=ft.FontWeight.BOLD,
                        color=COR_TEXTO_SECUNDARIO,
                    ),
                ],
            ),
        )

    def criar_cartao(produto, origem="inicio"):
        nome = produto["nome"]
        no_carrinho = nome in carrinho
        no_carrinho_tela = origem == "carrinho"
        cor_tag = cor_categoria(produto["categoria"])

        if no_carrinho_tela:
            marcado = nome in selecionados_carrinho
            acao_carrinho = lambda e, p=produto: remover_do_carrinho(p)
            icone_carrinho = ft.Icons.DELETE_OUTLINE_ROUNDED
            dica_carrinho = "Remover do carrinho"
            cor_icone = COR_DESTAQUE
            acao_selecao = lambda e, p=produto: selecionar_carrinho(
                p, e.control.value
            )
        else:
            marcado = nome in selecionados
            acao_carrinho = lambda e, p=produto: alternar_carrinho(p)
            icone_carrinho = (
                ft.Icons.SHOPPING_CART_CHECKOUT_ROUNDED
                if no_carrinho
                else ft.Icons.ADD_SHOPPING_CART_ROUNDED
            )
            dica_carrinho = (
                "Remover do carrinho"
                if no_carrinho
                else "Adicionar ao carrinho"
            )
            cor_icone = COR_VERDE if no_carrinho else COR_DESTAQUE
            acao_selecao = lambda e, p=produto: selecionar_catalogo(
                p, e.control.value
            )

        return ft.Container(
            col={"xs": 6, "sm": 4, "md": 3, "lg": 2, "xl": 2},
            height=270,
            padding=11,
            bgcolor=COR_SUPERFICIE,
            border=ft.Border.all(1, COR_BORDA),
            border_radius=18,
            shadow=ft.BoxShadow(
                blur_radius=13,
                spread_radius=0,
                color=COR_SOMBRA,
                offset=ft.Offset(0, 4),
            ),
            content=ft.Column(
                spacing=5,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Checkbox(
                                value=marcado,
                                active_color=COR_DESTAQUE,
                                check_color=COR_SUPERFICIE,
                                scale=0.9,
                                on_change=acao_selecao,
                            ),
                            ft.Container(
                                width=36,
                                height=36,
                                border_radius=12,
                                bgcolor=(
                                    COR_VERDE_CLARO
                                    if no_carrinho and not no_carrinho_tela
                                    else COR_DESTAQUE_CLARO
                                ),
                                alignment=ft.Alignment.CENTER,
                                content=ft.IconButton(
                                    icon=icone_carrinho,
                                    tooltip=dica_carrinho,
                                    icon_color=cor_icone,
                                    icon_size=18,
                                    on_click=acao_carrinho,
                                ),
                            ),
                        ],
                    ),
                    ft.Container(
                        height=119,
                        width=float("inf"),
                        alignment=ft.Alignment.CENTER,
                        content=criar_imagem_produto(produto),
                    ),
                    ft.Container(
                        padding=ft.Padding.symmetric(
                            horizontal=9, vertical=3
                        ),
                        border_radius=20,
                        bgcolor=fundo_categoria(cor_tag),
                        content=ft.Text(
                            produto["categoria"],
                            size=9,
                            weight=ft.FontWeight.BOLD,
                            color=cor_tag,
                        ),
                    ),
                    ft.Text(
                        nome,
                        size=12,
                        weight=ft.FontWeight.BOLD,
                        color=COR_TEXTO_PRINCIPAL,
                        text_align=ft.TextAlign.CENTER,
                        max_lines=2,
                        height=32,
                    ),
                    ft.Text(
                        moeda(produto["preco"]),
                        size=17,
                        weight=ft.FontWeight.BOLD,
                        color=COR_DESTAQUE,
                    ),
                ],
            ),
        )

    def criar_resumo(lista, origem="inicio"):
        conjunto = (
            selecionados_carrinho
            if origem == "carrinho"
            else selecionados
        )
        escolhidos = [p for p in lista if p["nome"] in conjunto]
        total = sum(p["preco"] for p in escolhidos)

        return ft.Container(
            padding=ft.Padding.symmetric(horizontal=18, vertical=13),
            bgcolor=COR_DESTAQUE_CLARO,
            border=ft.Border.all(1, "#F5C9DE"),
            border_radius=15,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                wrap=True,
                controls=[
                    ft.Row(
                        spacing=8,
                        controls=[
                            ft.Icon(
                                ft.Icons.CHECK_CIRCLE_OUTLINE_ROUNDED,
                                color=COR_DESTAQUE,
                                size=19,
                            ),
                            ft.Text(
                                f"{len(escolhidos)} produto(s) selecionado(s)",
                                weight=ft.FontWeight.BOLD,
                                color=COR_DESTAQUE,
                                size=13,
                            ),
                        ],
                    ),
                    ft.Text(
                        moeda(total),
                        size=19,
                        weight=ft.FontWeight.BOLD,
                        color=COR_DESTAQUE,
                    ),
                ],
            ),
        )

    def botao_categoria(nome):
        ativo = categoria_ativa == nome
        cor = cor_categoria(nome)
        return ft.Button(
            content=ft.Text(nome, size=11, weight=ft.FontWeight.BOLD),
            bgcolor=COR_DESTAQUE if ativo else fundo_categoria(cor),
            color=COR_SUPERFICIE if ativo else cor,
            height=39,
            style=ft.ButtonStyle(
                shape=ft.RoundedRectangleBorder(radius=12),
                padding=ft.Padding.symmetric(horizontal=15),
            ),
            on_click=lambda e, c=nome: selecionar_categoria(c),
        )

    def selecionar_categoria(nome):
        nonlocal categoria_ativa
        categoria_ativa = nome
        busca.value = ""
        atualizar_tela()

    def obter_resultados():
        termo = (busca.value or "").lower().strip()
        return [
            p for p in produtos
            if termo in p["nome"].lower()
            or termo in p["categoria"].lower()
        ]

    def pesquisar(e):
        atualizar_tela()

    busca.on_change = pesquisar

    def botao_realizar_pedido():
        return ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            controls=[
                ft.Button(
                    content=ft.Row(
                        spacing=8,
                        controls=[
                            ft.Icon(ft.Icons.SHOPPING_BAG_OUTLINED),
                            ft.Text(
                                f"REALIZAR PEDIDO ({len(selecionados)})"
                            ),
                        ],
                    ),
                    bgcolor=COR_DESTAQUE,
                    color=COR_SUPERFICIE,
                    height=48,
                    style=ft.ButtonStyle(
                        shape=ft.RoundedRectangleBorder(radius=13)
                    ),
                    on_click=realizar_pedido_selecionados,
                )
            ],
        )

    def realizar_pedido(itens):
        if not itens:
            mostrar_aviso(
                "Selecione pelo menos um produto para realizar o pedido."
            )
            return

        total = sum(p["preco"] for p in itens)
        historico.append({
            "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "itens": [
                {"nome": p["nome"], "preco": p["preco"]}
                for p in itens
            ],
            "total": total,
        })

        for p in itens:
            nome = p["nome"]
            selecionados.discard(nome)
            selecionados_carrinho.discard(nome)
            carrinho.discard(nome)

        abrir_tela("historico")
        mostrar_aviso("Pedido registrado com sucesso.", COR_VERDE)

    def realizar_pedido_selecionados(e=None):
        itens = [p for p in produtos if p["nome"] in selecionados]
        realizar_pedido(itens)

    def cancelar_pedido(pedido):
        if pedido in historico:
            historico.remove(pedido)
        atualizar_tela()
        mostrar_aviso("Pedido cancelado com sucesso.", COR_DESTAQUE)

    def titulo_secao(titulo, subtitulo=None, cor=COR_DESTAQUE, icone=None):
        itens = []
        if icone:
            itens.append(ft.Icon(icone, color=cor, size=22))
        itens.append(
            ft.Text(
                titulo,
                size=20,
                weight=ft.FontWeight.BOLD,
                color=COR_TEXTO_PRINCIPAL,
            )
        )
        linha = ft.Row(
            spacing=9,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=itens,
        )
        controles = [linha]
        if subtitulo:
            controles.append(
                ft.Text(
                    subtitulo,
                    size=12,
                    color=COR_TEXTO_SECUNDARIO,
                )
            )
        return ft.Column(spacing=3, controls=controles)

    def montar_inicio():
        termo = (busca.value or "").strip()
        conteudo = []

        if termo:
            exibidos = obter_resultados()
            conteudo.append(
                titulo_secao(
                    "Resultados da pesquisa",
                    f"{len(exibidos)} produto(s) encontrado(s)",
                    COR_DESTAQUE,
                    ft.Icons.SEARCH_ROUNDED,
                )
            )

            if exibidos:
                conteudo.append(
                    ft.ResponsiveRow(
                        spacing=12,
                        run_spacing=12,
                        controls=[
                            criar_cartao(p, "inicio") for p in exibidos
                        ],
                    )
                )
                conteudo.append(criar_resumo(exibidos, "inicio"))
                if selecionados:
                    conteudo.append(botao_realizar_pedido())
            else:
                conteudo.append(
                    ft.Container(
                        padding=35,
                        alignment=ft.Alignment.CENTER,
                        content=ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            controls=[
                                ft.Icon(
                                    ft.Icons.SEARCH_OFF_ROUNDED,
                                    size=38,
                                    color=COR_TEXTO_SECUNDARIO,
                                ),
                                ft.Text(
                                    "Nenhum produto encontrado.",
                                    size=16,
                                    color=COR_TEXTO_SECUNDARIO,
                                    text_align=ft.TextAlign.CENTER,
                                ),
                            ],
                        ),
                    )
                )

        else:
            if categoria_ativa == "TODOS":
                exibidos = [
                    p for p in produtos
                    if p["categoria"] != "ACESSÓRIOS"
                ]
            else:
                exibidos = [
                    p for p in produtos
                    if p["categoria"] == categoria_ativa
                ]

            conteudo.extend([
                # Banner com os textos centralizados.
                ft.Container(
                    padding=ft.Padding.symmetric(
                        horizontal=22, vertical=22
                    ),
                    bgcolor=COR_AZUL_CLARO,
                    border_radius=20,
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=7,
                        controls=[
                            ft.Container(
                                width=54,
                                height=54,
                                border_radius=17,
                                bgcolor=COR_SUPERFICIE,
                                alignment=ft.Alignment.CENTER,
                                content=ft.Icon(
                                    ft.Icons.CATEGORY_ROUNDED,
                                    size=30,
                                    color=COR_DESTAQUE,
                                ),
                            ),
                            ft.Text(
                                "BEM-VINDO À ACUBES",
                                size=11,
                                weight=ft.FontWeight.BOLD,
                                color=COR_DESTAQUE,
                                text_align=ft.TextAlign.CENTER,
                            ),
                            ft.Text(
                                "Encontre seu próximo desafio.",
                                size=23,
                                weight=ft.FontWeight.BOLD,
                                color=COR_TEXTO_PRINCIPAL,
                                text_align=ft.TextAlign.CENTER,
                            ),
                            ft.Text(
                                "Cubos, acessórios e kits para todos os níveis.",
                                size=12,
                                color=COR_TEXTO_SECUNDARIO,
                                text_align=ft.TextAlign.CENTER,
                            ),
                        ],
                    ),
                ),
                titulo_secao(
                    "Explore as categorias",
                    "Escolha uma categoria para encontrar seus produtos.",
                    COR_AZUL,
                    ft.Icons.GRID_VIEW_ROUNDED,
                ),
                ft.Row(
                    wrap=True,
                    spacing=8,
                    run_spacing=8,
                    alignment=ft.MainAxisAlignment.CENTER,
                    controls=[
                        botao_categoria(c) for c in categorias
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    wrap=True,
                    controls=[
                        titulo_secao(
                            "Catálogo de cubos e kits"
                            if categoria_ativa == "TODOS"
                            else categoria_ativa,
                            f"{len(exibidos)} produtos disponíveis",
                            COR_DESTAQUE,
                            ft.Icons.CATEGORY_ROUNDED,
                        ),
                        ft.Container(
                            padding=ft.Padding.symmetric(
                                horizontal=12, vertical=7
                            ),
                            border_radius=20,
                            bgcolor=COR_VERDE_CLARO,
                            content=ft.Text(
                                "CATÁLOGO",
                                size=10,
                                weight=ft.FontWeight.BOLD,
                                color=COR_VERDE,
                            ),
                        ),
                    ],
                ),
            ])

            if exibidos:
                conteudo.append(
                    ft.ResponsiveRow(
                        spacing=12,
                        run_spacing=12,
                        controls=[
                            criar_cartao(p, "inicio") for p in exibidos
                        ],
                    )
                )

                if categoria_ativa == "TODOS":
                    acessorios = [
                        p for p in produtos
                        if p["categoria"] == "ACESSÓRIOS"
                    ]
                    conteudo.extend([
                        ft.Container(
                            padding=ft.Padding.only(top=15),
                            content=ft.Divider(
                                color=COR_BORDA,
                                thickness=1,
                            ),
                        ),
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            wrap=True,
                            controls=[
                                titulo_secao(
                                    "Acessórios",
                                    "Itens para complementar sua coleção.",
                                    COR_DESTAQUE,
                                    ft.Icons.EXTENSION_ROUNDED,
                                ),
                                ft.Container(
                                    padding=ft.Padding.symmetric(
                                        horizontal=12, vertical=7
                                    ),
                                    border_radius=20,
                                    bgcolor=COR_LARANJA_CLARO,
                                    content=ft.Text(
                                        "6 ITENS",
                                        size=10,
                                        weight=ft.FontWeight.BOLD,
                                        color=COR_LARANJA,
                                    ),
                                ),
                            ],
                        ),
                        ft.ResponsiveRow(
                            spacing=12,
                            run_spacing=12,
                            controls=[
                                criar_cartao(p, "inicio")
                                for p in acessorios
                            ],
                        ),
                        criar_resumo(produtos, "inicio"),
                    ])
                else:
                    conteudo.append(criar_resumo(exibidos, "inicio"))

                if selecionados:
                    conteudo.append(botao_realizar_pedido())
            else:
                conteudo.append(
                    ft.Container(
                        padding=30,
                        alignment=ft.Alignment.CENTER,
                        content=ft.Text(
                            "Nenhum produto encontrado nesta categoria.",
                            size=16,
                            color=COR_TEXTO_SECUNDARIO,
                            text_align=ft.TextAlign.CENTER,
                        ),
                    )
                )

        return ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=18,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Container(
                    width=float("inf"),
                    padding=ft.Padding.symmetric(
                        horizontal=24, vertical=22
                    ),
                    content=ft.Column(
                        spacing=17,
                        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                        controls=conteudo,
                    ),
                )
            ],
        )

    def obter_produtos_carrinho():
        return [
            p for p in produtos
            if p["nome"] in carrinho
        ]

    def montar_carrinho():
        itens = obter_produtos_carrinho()

        if not itens:
            return ft.Container(
                expand=True,
                alignment=ft.Alignment.CENTER,
                padding=25,
                content=ft.Column(
                    expand=True,
                    alignment=ft.MainAxisAlignment.CENTER,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=13,
                    controls=[
                        ft.Container(
                            width=110,
                            height=110,
                            border_radius=32,
                            bgcolor=COR_DESTAQUE_CLARO,
                            alignment=ft.Alignment.CENTER,
                            content=ft.Icon(
                                ft.Icons.SHOPPING_CART_OUTLINED,
                                size=52,
                                color=COR_DESTAQUE,
                            ),
                        ),
                        ft.Text(
                            "Seu carrinho está vazio",
                            size=21,
                            weight=ft.FontWeight.BOLD,
                            color=COR_TEXTO_PRINCIPAL,
                            text_align=ft.TextAlign.CENTER,
                        ),
                        ft.Text(
                            "Adicione produtos ao carrinho\npara continuar.",
                            size=13,
                            color=COR_TEXTO_SECUNDARIO,
                            text_align=ft.TextAlign.CENTER,
                        ),
                        ft.Container(height=8),
                        ft.Button(
                            content=ft.Row(
                                spacing=8,
                                controls=[
                                    ft.Icon(ft.Icons.STORE_OUTLINED),
                                    ft.Text("Explorar produtos"),
                                ],
                            ),
                            bgcolor=COR_DESTAQUE,
                            color=COR_SUPERFICIE,
                            height=46,
                            style=ft.ButtonStyle(
                                shape=ft.RoundedRectangleBorder(radius=13)
                            ),
                            on_click=voltar_inicio,
                        ),
                    ],
                ),
            )

        total = sum(p["preco"] for p in itens)
        selecionados_lista = [
            p for p in itens
            if p["nome"] in selecionados_carrinho
        ]
        total_selecionado = sum(
            p["preco"] for p in selecionados_lista
        )

        return ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=16,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    padding=ft.Padding.symmetric(
                        horizontal=22, vertical=18
                    ),
                    content=criar_cabecalho_interno(
                        "Meu carrinho",
                        "Revise os produtos adicionados.",
                    ),
                ),
                ft.Container(
                    padding=ft.Padding.symmetric(horizontal=22),
                    content=ft.ResponsiveRow(
                        spacing=12,
                        run_spacing=12,
                        controls=[
                            criar_cartao(p, "carrinho")
                            for p in itens
                        ],
                    ),
                ),
                ft.Container(
                    padding=18,
                    margin=ft.Margin.symmetric(horizontal=22),
                    bgcolor=COR_AZUL_CLARO,
                    border_radius=18,
                    content=ft.Column(
                        spacing=13,
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(
                                        "Produtos no carrinho",
                                        color=COR_TEXTO_SECUNDARIO,
                                    ),
                                    ft.Text(
                                        str(len(itens)),
                                        weight=ft.FontWeight.BOLD,
                                        color=COR_TEXTO_PRINCIPAL,
                                    ),
                                ],
                            ),
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(
                                        "Valor total",
                                        color=COR_TEXTO_SECUNDARIO,
                                    ),
                                    ft.Text(
                                        moeda(total),
                                        weight=ft.FontWeight.BOLD,
                                        color=COR_TEXTO_PRINCIPAL,
                                    ),
                                ],
                            ),
                            ft.Divider(color=COR_BORDA),
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(
                                        "Total selecionado",
                                        weight=ft.FontWeight.BOLD,
                                        color=COR_TEXTO_PRINCIPAL,
                                    ),
                                    ft.Text(
                                        moeda(total_selecionado),
                                        size=20,
                                        weight=ft.FontWeight.BOLD,
                                        color=COR_DESTAQUE,
                                    ),
                                ],
                            ),
                        ],
                    ),
                ),
                ft.Button(
                    content=ft.Text("REALIZAR PEDIDO"),
                    bgcolor=COR_DESTAQUE,
                    color=COR_SUPERFICIE,
                    height=48,
                    disabled=not selecionados_lista,
                    style=ft.ButtonStyle(
                        shape=ft.RoundedRectangleBorder(radius=13)
                    ),
                    on_click=lambda e: realizar_pedido(
                        selecionados_lista
                    ),
                ),
                ft.Container(height=10),
            ],
        )

    def montar_historico():
        conteudo = [
            criar_cabecalho_interno(
                "Meus pedidos",
                "Acompanhe os pedidos realizados.",
            )
        ]

        if not historico:
            conteudo.append(
                ft.Container(
                    padding=35,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=10,
                        controls=[
                            ft.Container(
                                width=90,
                                height=90,
                                border_radius=28,
                                bgcolor=COR_AMARELO_CLARO,
                                alignment=ft.Alignment.CENTER,
                                content=ft.Icon(
                                    ft.Icons.RECEIPT_LONG_OUTLINED,
                                    size=45,
                                    color=COR_LARANJA,
                                ),
                            ),
                            ft.Text(
                                "Você ainda não realizou pedidos.",
                                size=17,
                                weight=ft.FontWeight.BOLD,
                                color=COR_TEXTO_PRINCIPAL,
                                text_align=ft.TextAlign.CENTER,
                            ),
                            ft.Text(
                                "Quando fizer um pedido, ele aparecerá aqui.",
                                size=13,
                                color=COR_TEXTO_SECUNDARIO,
                                text_align=ft.TextAlign.CENTER,
                            ),
                        ],
                    ),
                )
            )
        else:
            for numero, pedido in enumerate(reversed(historico), 1):
                itens_pedido = [
                    ft.Text(
                        f"{item['nome']} — {moeda(item['preco'])}",
                        size=13,
                        color=COR_TEXTO_PRINCIPAL,
                    )
                    for item in pedido["itens"]
                ]

                conteudo.append(
                    ft.Container(
                        padding=18,
                        bgcolor=COR_SUPERFICIE,
                        border=ft.Border.all(1, COR_BORDA),
                        border_radius=17,
                        shadow=ft.BoxShadow(
                            blur_radius=10,
                            spread_radius=0,
                            color=COR_SOMBRA,
                            offset=ft.Offset(0, 3),
                        ),
                        content=ft.Column(
                            spacing=10,
                            controls=[
                                ft.Row(
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    controls=[
                                        ft.Text(
                                            f"Pedido #{len(historico) - numero + 1}",
                                            size=17,
                                            weight=ft.FontWeight.BOLD,
                                            color=COR_DESTAQUE,
                                        ),
                                        ft.Container(
                                            padding=ft.Padding.symmetric(
                                                horizontal=10, vertical=5
                                            ),
                                            border_radius=15,
                                            bgcolor=COR_VERDE_CLARO,
                                            content=ft.Text(
                                                "REGISTRADO",
                                                size=9,
                                                weight=ft.FontWeight.BOLD,
                                                color=COR_VERDE,
                                            ),
                                        ),
                                    ],
                                ),
                                ft.Text(
                                    pedido["data"],
                                    size=12,
                                    color=COR_TEXTO_SECUNDARIO,
                                ),
                                ft.Divider(color=COR_BORDA),
                                *itens_pedido,
                                ft.Divider(color=COR_BORDA),
                                ft.Row(
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    controls=[
                                        ft.Text(
                                            f"{len(pedido['itens'])} produto(s)",
                                            weight=ft.FontWeight.BOLD,
                                        ),
                                        ft.Text(
                                            moeda(pedido["total"]),
                                            size=19,
                                            weight=ft.FontWeight.BOLD,
                                            color=COR_DESTAQUE,
                                        ),
                                    ],
                                ),
                                ft.Row(
                                    alignment=ft.MainAxisAlignment.END,
                                    controls=[
                                        ft.Button(
                                            content=ft.Row(
                                                spacing=6,
                                                controls=[
                                                    ft.Icon(
                                                        ft.Icons.CANCEL_OUTLINED,
                                                        size=17,
                                                    ),
                                                    ft.Text("CANCELAR PEDIDO"),
                                                ],
                                            ),
                                            bgcolor=COR_DESTAQUE_CLARO,
                                            color=COR_DESTAQUE,
                                            height=39,
                                            style=ft.ButtonStyle(
                                                shape=ft.RoundedRectangleBorder(
                                                    radius=11
                                                )
                                            ),
                                            on_click=lambda e, p=pedido: cancelar_pedido(p),
                                        )
                                    ],
                                ),
                            ],
                        ),
                    )
                )

        return ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=16,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    padding=ft.Padding.symmetric(
                        horizontal=22, vertical=20
                    ),
                    content=ft.Column(
                        spacing=17,
                        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
                        controls=conteudo,
                    ),
                )
            ],
        )

    def criar_navegacao():
        def item_navegacao(rotulo, icone, tela):
            ativo = tela_atual == tela
            return ft.Container(
                expand=True,
                padding=ft.Padding.symmetric(vertical=7),
                border_radius=13,
                bgcolor=COR_DESTAQUE_CLARO if ativo else COR_SUPERFICIE,
                on_click=lambda e: abrir_tela(tela),
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=3,
                    controls=[
                        ft.Icon(
                            icone,
                            color=COR_DESTAQUE if ativo else COR_TEXTO_SECUNDARIO,
                            size=22,
                        ),
                        ft.Text(
                            rotulo,
                            size=11,
                            weight=(
                                ft.FontWeight.BOLD
                                if ativo
                                else ft.FontWeight.NORMAL
                            ),
                            color=(
                                COR_DESTAQUE
                                if ativo
                                else COR_TEXTO_SECUNDARIO
                            ),
                            text_align=ft.TextAlign.CENTER,
                        ),
                    ],
                ),
            )

        return ft.Container(
            bgcolor=COR_SUPERFICIE,
            border=ft.Border.only(
                top=ft.BorderSide(1, COR_BORDA)
            ),
            padding=ft.Padding.symmetric(
                horizontal=18, vertical=7
            ),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_AROUND,
                controls=[
                    item_navegacao(
                        "Início", ft.Icons.HOME_ROUNDED, "inicio"
                    ),
                    item_navegacao(
                        "Meus pedidos",
                        ft.Icons.RECEIPT_LONG_OUTLINED,
                        "historico",
                    ),
                ],
            ),
        )

    def atualizar_tela():
        atualizar_contador()

        if tela_atual == "inicio":
            area_conteudo.content = montar_inicio()
        elif tela_atual == "carrinho":
            area_conteudo.content = montar_carrinho()
        elif tela_atual == "historico":
            area_conteudo.content = montar_historico()

        layout.controls[-1] = criar_navegacao()
        page.update()

    cabecalho = ft.Container(
        bgcolor=COR_SUPERFICIE,
        padding=ft.Padding.symmetric(
            horizontal=22, vertical=13
        ),
        border=ft.Border.only(
            bottom=ft.BorderSide(1, COR_BORDA)
        ),
        content=ft.Row(
            spacing=15,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Container(
                    on_click=voltar_inicio,
                    content=ft.Column(
                        spacing=0,
                        controls=[
                            ft.Text(
                                "ACUBES",
                                size=29,
                                weight=ft.FontWeight.BOLD,
                                color=COR_DESTAQUE,
                            ),
                            ft.Text(
                                "CUBOS MÁGICOS",
                                size=8,
                                weight=ft.FontWeight.BOLD,
                                color=COR_TEXTO_SECUNDARIO,
                            ),
                        ],
                    ),
                ),
                busca,
                ft.Button(
                    content=ft.Row(
                        spacing=7,
                        controls=[
                            ft.Icon(
                                ft.Icons.SHOPPING_CART_OUTLINED,
                                color=COR_SUPERFICIE,
                                size=19,
                            ),
                            contador,
                        ],
                    ),
                    bgcolor=COR_DESTAQUE,
                    color=COR_SUPERFICIE,
                    height=46,
                    style=ft.ButtonStyle(
                        shape=ft.RoundedRectangleBorder(radius=13)
                    ),
                    on_click=lambda e: abrir_tela("carrinho"),
                ),
            ],
        ),
    )

    layout = ft.Column(
        expand=True,
        spacing=0,
        controls=[
            cabecalho,
            area_conteudo,
            ft.Container(),
        ],
    )

    page.add(layout)
    atualizar_tela()


if __name__ == "__main__":
    ft.run(main)

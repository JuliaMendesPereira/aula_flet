import flet as ft


jogadores = []

def main(page: ft.Page):
    page.title = "Sistema de Jogadores de Basquete"
    page.theme_mode = "dark"
    page.window_width = 600
    page.window_height = 600

    
    nome = ft.TextField(label="Nome do Jogador", width=300,focused_border_color=ft.Colors.PURPLE)
    altura = ft.TextField(label="Altura ", width=150,focused_border_color=ft.Colors.PURPLE)
    posicao = ft.TextField(label="Posição", width=150,focused_border_color=ft.Colors.PURPLE)
    numero = ft.TextField(label="Número", width=100,focused_border_color=ft.Colors.PURPLE)

    
    lista_jogadores = ft.Column()

   
    def atualizar_lista():
        lista_jogadores.controls.clear()
        for i, jogador in enumerate(jogadores):
            lista_jogadores.controls.append(
                ft.Row([
                    ft.Text(f"{jogador['nome']} | {jogador['altura']}cm | {jogador['posicao']} | #{jogador['numero']}", expand=True,size=40,color="Yellow"),
                    ft.IconButton(icon=ft.Icons.DELETE, on_click=lambda e, index=i: remover_jogador(index), tooltip="Remover")
                ])
            )
        page.update()

    
    def adicionar_jogador(e):
        if nome.value and altura.value and posicao.value and numero.value:
            jogadores.append({
                "nome": nome.value,
                "altura": altura.value,
                "posicao": posicao.value,
                "numero": numero.value
            })
            nome.value = altura.value = posicao.value = numero.value = ""
            atualizar_lista()
        else:
            page.snack_bar = ft.SnackBar(ft.Text("Preencha todos os campos!"), open=True)
            page.update()

    
    def remover_jogador(index):
        del jogadores[index]
        atualizar_lista()

    
    botao_adicionar = ft.ElevatedButton("Adicionar Jogador", on_click=adicionar_jogador)

    
    page.add(
        ft.Column([
            ft.Row([nome, altura]),
            ft.Row([posicao, numero]),
            botao_adicionar,
            ft.Divider(),
            ft.Text("Lista de Jogadores:", size=18, weight="bold"),
            lista_jogadores
        ])
    )

    atualizar_lista()

ft.app(target=main)

import os
import sys
import time
from datetime import datetime
from rich.console import Console

console = Console()

def limpar():
    os.system("clear")

def digitar(texto, delay=0.02):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def hora_atual():
    return datetime.now().strftime("%H:%M:%S")

# Cabeçalho
def cabecalho():
    hora = hora_atual()
    caixa_hora = f"[magenta]╔════════╗[/magenta]\n[magenta]╚══{hora}[/magenta]"
    largura_wspam = 15
    espacos = (largura_wspam - len("WSPAM")) // 2
    caixa_wspam = f"[green]╔{'═'*largura_wspam}╗[/green]\n[green]║{' '*espacos}WSPAM{' '*espacos}[/green]\n[green]╚Doctor Coringa Lunático[/green]"
    return f"{caixa_hora}\n{caixa_wspam}"

# Cria caixinha para exibir mensagens
def criar_caixinha_mensagem(mensagem):
    linhas = mensagem.split('\n')
    largura = max(len(l) for l in linhas) + 2
    topo = f"[red]╔{'═'*largura}╗[/red]"
    corpo = ""
    for l in linhas:
        corpo += f"[green]║ {l}{' '*(largura - len(l) -1)}[/green]\n"
    rodape = f"[green]╚{'═'*largura}╝[/green]"
    caixa = f"{topo}\n{corpo}{rodape}"
    return caixa

# Mensagens detalhadas para cada opção + aviso fixo
mensagens = {
    1: "⚡ Denúncia Relâmpago:\nAlerta rápido sobre números suspeitos. Ajuda na verificação e na triagem de forma instantânea.\nLembrando que isto não é para banir números. Apenas para ajudar no processo.",
    2: "🚀 Denúncia Turbinada:\nEnvia alertas detalhados e completos, agilizando a análise de números suspeitos.\nLembrando que isto não é para banir números. Apenas para ajudar no processo.",
    3: "🕵️ Denúncia Misteriosa:\nRegistra discretamente atividades suspeitas sem interferir no número.\nLembrando que isto não é para banir números. Apenas para ajudar no processo.",
    4: "💀 Denúncia do Caos:\nSinaliza spam massivo ou prejudicial de forma eficaz, auxiliando na triagem.\nLembrando que isto não é para banir números. Apenas para ajudar no processo.",
    5: "🤡 Denúncia da Loucura:\nReporta mensagens perturbadoras e incomuns, ajudando na análise de casos fora do padrão.\nLembrando que isto não é para banir números. Apenas para ajudar no processo.",
    6: "♾️ Denúncia Infinita:\nEnvia mensagens contínuas até cancelamento manual, sem bloquear o número.\nLembrando que isto não é para banir números. Apenas para ajudar no processo.",
    7: "🧟 Denúncia Zumbi:\nMonitora números repetitivos ou reincidentes, mantendo registro e controle.\nLembrando que isto não é para banir números. Apenas para ajudar no processo.",
    8: "👾 Denúncia Hacker:\nInvestiga atividades suspeitas de fraude ou invasão, coletando informações úteis.\nLembrando que isto não é para banir números. Apenas para ajudar no processo.",
    9: "🃏 Denúncia Coringa:\nPara casos complexos ou estratégicos, auxilia na triagem de situações delicadas.\nLembrando que isto não é para banir números. Apenas para ajudar no processo."
}

def mostrar_mensagem_e_pedir_numero(opcao):
    limpar()
    console.print(cabecalho())
    msg = mensagens[opcao]
    console.print(criar_caixinha_mensagem(msg))
    console.print("[green]> Pressione ENTER para continuar...[/green]")
    input()
    console.print("[green]Digite o número alvo (ou SOS para limpar):[/green]")
    numero = input("> ").strip()
    if numero.lower() == "sos":
        limpar()
        console.print("[yellow]Tela limpa com SOS![/yellow]")
        return None
    return numero

# Menu do painel
def criar_menu_caixa():
    opcoes = [
        "1⚡ Denúncia Relâmpago",
        "2🚀 Denúncia Turbinada",
        "3🕵️ Denúncia Misteriosa",
        "4💀 Denúncia do Caos",
        "5🤡 Denúncia da Loucura",
        "6♾️ Denúncia Infinita",
        "7🧟 Denúncia Zumbi",
        "8👾 Denúncia Hacker",
        "9🃏 Denúncia Coringa"
    ]
    largura = max(len(op) for op in opcoes) + 2
    topo = f"[red]╔{'═'*largura}╗[/red]"
    titulo_texto = "PAINEL"
    espacos_antes = (largura - len(titulo_texto)) // 2
    espacos_depois = largura - len(titulo_texto) - espacos_antes
    titulo = f"[red]║{' '*espacos_antes}{titulo_texto}{' '*espacos_depois}[/red]"
    separador = f"[red]╠{'═'*largura}╝[/red]"
    corpo = ""
    for op in opcoes:
        corpo += f"[green]║ {op}{' '*(largura - len(op) -1)}[/green]\n"
    rodape = f"[green]╚{'═'*largura}╝[/green]"
    caixa = f"{topo}\n{titulo}\n{separador}\n{corpo}{rodape}"
    return caixa

def executar_opcao(numero_opcao):
    numero = mostrar_mensagem_e_pedir_numero(numero_opcao)
    if numero is None:
        return
    if numero_opcao == 6:
        digitar(f"[green]Denúncia infinita iniciada para {numero}[/green]")
    else:
        console.print(f"[cyan]Número {numero} registrado para a ação selecionada.[/cyan]")
    console.print("[green]> Pressione ENTER para voltar ao menu...[/green]")
    input()

def main():
    while True:
        limpar()
        console.print(cabecalho())
        console.print(criar_menu_caixa())
        console.print("[green]Digite o número da opção (ou SOS para limpar, 0 para sair):[/green]")
        escolha = input("> ").strip()
        if escolha.lower() == "sos":
            limpar()
            console.print("[yellow]Tela limpa com SOS![/yellow]")
            time.sleep(1)
            continue
        if escolha.lower() in ["sair", "exit", "0"]:
            digitar("[green]Saindo do painel... até logo![/green]")
            break
        if escolha.isdigit() and 1 <= int(escolha) <= 9:
            executar_opcao(int(escolha))
        else:
            digitar("[red]Opção inválida! Tente novamente.[/red]")
            time.sleep(1)

if __name__ == "__main__":
    limpar()
    main()

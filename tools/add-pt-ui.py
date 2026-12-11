# -*- coding: utf-8 -*-
"""Add Portuguese (Brasil) UI strings: C# T(fr,en) -> T(fr,en,pt) and HTML data-pt attrs."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# English UI string -> Portuguese (Brasil)
EN_PT: dict[str, str] = {
    "No Bluetooth adapter found.": "Nenhum adaptador Bluetooth encontrado.",
    "Lost the connection to the headphones.": "Conexão com o fone perdida.",
    " - connected": " - conectado",
    "Connected": "Conectado",
    " (charging)": " (carregando)",
    "Stop": "Parar",
    "Start": "Iniciar",
    "Equalizer": "Equalizador",
    "Windows language": "Idioma do Windows",
    "Disconnected": "Desconectado",
    "Blocks out the noise around you.": "Bloqueia o ruído ao seu redor.",
    "Lets outside sounds in.": "Deixa entrar os sons externos.",
    "Cuts out wind noise outdoors.": "Corta o barulho do vento ao ar livre.",
    "Natural sound, no processing.": "Som natural, sem processamento.",
    "Adjustable in Ambient sound mode": "Ajustável no modo Som ambiente",
    "Hands-free on": "Mãos livres ativo",
    "Off: HD stereo": "Desligado: estéreo HD",
    "Sony WH-1000XM4 headphones": "Fones Sony WH-1000XM4",
    "Noise": "Ruído",
    "Ambient": "Ambiente",
    "Wind": "Vento",
    "Off": "Desligado",
    "Ambient sound level": "Nível do som ambiente",
    "Focus on voice": "Foco na voz",
    "Headphones mic": "Microfone do fone",
    "Mic": "Microfone",
    "Pauses when you talk": "Pausa quando você fala",
    "Open XM4 Control": "Abrir XM4 Control",
    "Headphones battery low": "Bateria do fone baixa",
    "Settings…": "Configurações…",
    "Quit": "Sair",
    "Looking for the headphones…": "Procurando o fone…",
    "No WH-1000XM4 paired with this PC": "Nenhum WH-1000XM4 emparelhado neste PC",
    "Headphones not connected": "Fone não conectado",
    "Connecting…": "Conectando…",
    "battery ": "bateria ",
    "WH-1000XM4: ": "WH-1000XM4: ",
    "Pair them in Settings > Bluetooth & devices.": "Emparelhe em Configurações > Bluetooth e dispositivos.",
    "Turn them on or connect them to this PC: the app connects on its own.": "Ligue-o ou conecte a este PC: o app conecta sozinho.",
    "Home": "Início",
    "Sound": "Som",
    "Headphones": "Fone",
    "App": "Aplicativo",
    "Error": "Erro",
    "3D headphones: drag to rotate, double-click to reset": "Fone 3D: arraste para girar, clique duas vezes para resetar",
    "Sony WH-1000XM4 headphones": "Fones Sony WH-1000XM4",
    "3D headphones, arrow keys to rotate": "Fone 3D, setas para girar",
    "Drag to rotate · double-click to reset": "Arraste para girar · clique duas vezes para resetar",
    "Current mode": "Modo atual",
    "Ambient sound": "Som ambiente",
    "Lower ambient sound": "Diminuir som ambiente",
    "Raise ambient sound": "Aumentar som ambiente",
    "Enhances compressed music": "Melhora música comprimida",
    "Pause when taken off": "Pausa ao remover",
    "Pauses when you take them off": "Pausa quando você tira o fone",
    "Auto power off": "Desligamento automático",
    "Turns off when not worn": "Desliga quando não está em uso",
    "Audio mode": "Modo de áudio",
    "Noise cancelling": "Cancelamento de ruído",
    "Blocks out the noise": "Bloqueia o ruído",
    "Lets the outside in": "Deixa o ambiente entrar",
    "Wind noise reduction": "Redução do vento",
    "For walking outdoors": "Para uso ao ar livre",
    "Natural sound, no processing": "Som natural, sem processamento",
    "Maximum isolation": "Isolamento máximo",
    "Hear your surroundings": "Ouça o entorno",
    "Outdoors": "Ao ar livre",
    "Natural sound": "Som natural",
    "How much outside sound gets through, in Ambient sound mode.": "Quanto som externo passa, no modo Som ambiente.",
    "Lets voices through while turning down other noise.": "Deixa vozes passarem e atenua os outros ruídos.",
    "NC Optimizer": "Otimizador de cancelamento de ruído",
    "Tunes noise cancelling to your head, your glasses and the atmospheric pressure (on a plane). Wear the headphones and keep still for about fifteen seconds.": "Ajusta o cancelamento à sua cabeça, óculos e pressão atmosférica (no avião). Use o fone e fique parado por cerca de quinze segundos.",
    "When off, the headphones stay in high-quality stereo: Windows no longer switches them to “phone call” mode when an app opens the microphone (Teams, Discord…), but their mic can't be used.": "Desligado, o fone fica em estéreo de alta qualidade: o Windows não muda para o modo “chamada” quando um app abre o microfone (Teams, Discord…), mas o mic do fone não pode ser usado.",
    "Preset": "Predefinição",
    "Equalizer curve, drag the points": "Curva do equalizador, arraste os pontos",
    "Drag the points or use the scroll wheel. Changing a band switches to the Manual preset, as in the Sony app.": "Arraste os pontos ou use a rolagem. Alterar uma banda muda para Manual, como no app da Sony.",
    "Settings": "Configurações",
    "Device": "Dispositivo",
    "Battery": "Bateria",
    "Restores the detail lost when music is compressed.": "Restaura os detalhes perdidos na compressão da música.",
    "Pauses the music and lets sound through when you talk.": "Pausa a música e deixa o som passar quando você fala.",
    "Voice detection sensitivity": "Sensibilidade de detecção de voz",
    "High: reacts even when you speak softly.": "Alta: reage mesmo quando você fala baixo.",
    "Sensitivity": "Sensibilidade",
    "End of conversation mode": "Fim do modo conversa",
    "How long without talking before the music resumes.": "Quanto tempo sem falar até a música voltar.",
    "Voice focus during conversation": "Foco na voz durante a conversa",
    "Brings voices forward in the ambient sound let through.": "Destaca as vozes no som ambiente que passa.",
    "Pauses playback when you take the headphones off.": "Pausa a reprodução quando você tira o fone.",
    "Automatic power off": "Desligamento automático",
    "The headphones turn off on their own when you're not wearing them.": "O fone desliga sozinho quando você não está usando.",
    "Touch panel": "Painel touch",
    "Touch controls on the right earcup.": "Controles touch na concha direita.",
    "Voice guidance": "Guia de voz",
    "Spoken announcements from the headphones (connection, battery, mode…).": "Anúncios falados do fone (conexão, bateria, modo…).",
    "Turn off the headphones": "Desligar o fone",
    "Language · Langue": "Idioma",
    "Language of XM4 Control's windows, menu and notifications.": "Idioma das janelas, do menu e das notificações do XM4 Control.",
    "Language": "Idioma",
    "Start with Windows": "Iniciar com o Windows",
    "The app starts in the system tray, without a window.": "O app inicia na bandeja do sistema, sem janela.",
    "Keyboard shortcut": "Atalho de teclado",
    "From any app: noise cancelling → ambient sound → off.": "De qualquer app: cancelamento de ruído → som ambiente → desativado.",
    "Low battery alert": "Alerta de bateria baixa",
    "Windows notification when the headphones battery drops to 20%.": "Notificação do Windows quando a bateria do fone cai para 20%.",
    "About": "Sobre",
    "Control your Sony WH-1000XM4 from Windows, without the mobile app. Free software under the MIT license, not affiliated with Sony.": "Controle o Sony WH-1000XM4 no Windows, sem o app do celular. Software livre sob licença MIT, não afiliado à Sony.",
    "Source code on GitHub": "Código-fonte no GitHub",
    "3D headphones model": "Modelo 3D do fone",
    "The 3D headphones on the Home page come from the “SONY headphone WH-1000XM4” model by Chizuko V, licensed under CC BY 4.0.": "O fone 3D da página Início vem do modelo “SONY headphone WH-1000XM4” de Chizuko V, licença CC BY 4.0.",
    "View on Sketchfab": "Ver no Sketchfab",
    "Quit XM4 Control": "Sair do XM4 Control",
    "The headphones will turn off. You'll need to turn them back on with their button.": "O fone será desligado. Será preciso religá-lo pelo botão.",
    "Cancel": "Cancelar",
    "Turn off": "Desligar",
    # JS dynamic
    "Maximum isolation: the outside world goes quiet.": "Isolamento máximo: o mundo externo fica quieto.",
    "You hear what's going on around you.": "Você ouve o que acontece ao seu redor.",
    "Cuts out wind noise outdoors.": "Corta o barulho do vento ao ar livre.",
    " · charging": " · carregando",
    "Headphones disconnected": "Fone desconectado",
    "active": "ativo",
    "inactive": "inativo",
    "Unavailable": "Indisponível",
    "Hands-free profile on": "Perfil mãos livres ativo",
    "High-quality stereo, mic off": "Estéreo de alta qualidade, mic desligado",
    "Connected · AAC": "Conectado · AAC",
    "Manual": "Manual",
    "Custom 1": "Personalizado 1",
    "Custom 2": "Personalizado 2",
    "2.5k": "2,5k",
    "6.3k": "6,3k",
    "Auto": "Automática",
    "High": "Alta",
    "Low": "Baixa",
    "Short": "Curto",
    "Never": "Nunca",
    "preview": "prévia",
}

CS_T2 = re.compile(r'T\("((?:\\.|[^"\\])*)",\s*"((?:\\.|[^"\\])*)"\)')
# Already 3-arg: skip
CS_T3 = re.compile(r'T\("(?:\\.|[^"\\])*",\s*"(?:\\.|[^"\\])*",\s*"(?:\\.|[^"\\])*"\)')


def esc_cs(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"')


def patch_csharp(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    if path.name == "Lang.cs":
        return 0

    def repl(m: re.Match[str]) -> str:
        # Don't touch if this match is somehow already 3-arg (pattern won't)
        fr, en = m.group(1), m.group(2)
        # Skip if following chars already have third string - handled by pattern
        pt = EN_PT.get(en)
        if pt is None:
            return m.group(0)
        return f'T("{fr}", "{en}", "{esc_cs(pt)}")'

    # Avoid double-patching: only replace T("a","b") not already followed by ,"
    # Our pattern only matches 2-arg.
    new, n = CS_T2.subn(repl, text)
    # Fix cases that got partially wrong if already had 3 args - check for 4-arg mistakes
    if new != text:
        path.write_text(new, encoding="utf-8")
    return n


def patch_html(path: Path) -> int:
    text = path.read_text(encoding="utf-8")
    count = 0

    def add_attr(m: re.Match[str]) -> str:
        nonlocal count
        name, en = m.group(1), m.group(2)
        pt_name = "data-pt" if name == "data-en" else name.replace("data-en-", "data-pt-")
        # skip if already has pt sibling nearby in same tag - handled later
        pt = EN_PT.get(en)
        if pt is None:
            print(f"MISSING PT for HTML {name}={en!r}")
            return m.group(0)
        count += 1
        return f'{name}="{en}" {pt_name}="{pt}"'

    # data-en="..." or data-en-aria-label="..." etc.
    text2 = re.sub(r'(data-en(?:-[\w-]+)?)="([^"]*)"', add_attr, text)

    # Avoid duplicating if already present
    text2 = re.sub(
        r'(data-pt(?:-[\w-]+)?="[^"]*")\s+\1',
        r"\1",
        text2,
    )
    # If we ran twice, data-en="x" data-pt="y" data-en="x" data-pt="y" - clean duplicate data-en
    text2 = re.sub(
        r'(data-en(?:-[\w-]+)?="[^"]*")\s+(data-pt(?:-[\w-]+)?="[^"]*")\s+\1\s+\2',
        r"\1 \2",
        text2,
    )

    comment = (
        "<!--\n"
        "  Page écrite en français ; ?lang=en utilise data-en* ; ?lang=pt utilise data-pt*.\n"
        "  Un élément traduit ne contient que du texte.\n"
        "-->"
    )
    text2 = re.sub(
        r"<!--.*?Page écrite en français.*?-->",
        comment,
        text2,
        count=1,
        flags=re.S,
    )

    # Language title line
    text2 = text2.replace(
        'data-en="Language · Langue" data-pt="Idioma"',
        'data-en="Language · Langue" data-pt="Idioma"',
    )

    path.write_text(text2, encoding="utf-8")
    return count


def main() -> None:
    total = 0
    for f in (ROOT / "src").rglob("*.cs"):
        n = patch_csharp(f)
        if n:
            print(f"C# {n:3d}  {f.relative_to(ROOT)}")
            total += n
    html = ROOT / "src/Xm4Control.App/Web/index.html"
    n = patch_html(html)
    print(f"HTML attrs ~{n}  {html.relative_to(ROOT)}")
    print("done", total)


if __name__ == "__main__":
    main()

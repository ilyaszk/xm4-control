<p align="center"><img src="docs/logo.png" alt="Logo XM4 Control" width="128"></p>

# XM4 Control

[English](README.md) · [Français](README.fr.md) · **Português (Brasil)**

Controle o fone **Sony WH-1000XM4** no Windows 11: cancelamento de ruído, som ambiente, equalizador, bateria
e todos os ajustes do headset, direto na bandeja do sistema, sem o app Sony do celular. Alternativa não oficial
ao Sony Headphones Connect (agora Sound Connect), que existe só no smartphone.

<p>
  <img src="docs/flyout.png" alt="Popup na bandeja do sistema" height="300">
  <img src="docs/main.png" alt="Janela principal: modo atual, fone 3D, ajustes rápidos" height="300">
</p>

- **Estéreo durante chamadas**: o interruptor do microfone desliga o perfil Hands-Free do Windows, para o fone
  continuar em estéreo de alta qualidade em vez de cair no som mono de “chamada” quando Teams, Discord ou Zoom
  abre o microfone (use o mic do PC ou da webcam)
- **Popup na bandeja**: modo atual e bateria, cancelamento de ruído / som ambiente / vento / desligado,
  nível do som ambiente, interruptores de Microfone e Speak-to-Chat, acesso rápido ao equalizador
- **Janela principal**: modo atual e fone 3D, ajustes rápidos, páginas Som, Equalizador, Fone e Aplicativo
- **Atalho global `Ctrl + Alt + N`**: cancelamento de ruído → som ambiente → desligado, de qualquer app
- **Equalizador**: predefinições Sony, Clear Bass e 5 bandas ajustáveis com o mouse (arrastar ou rolagem)
- Otimizador de NC, Speak-to-Chat (sensibilidade, tempo), DSEE Extreme, pausa ao remover, desligamento
  automático, painel touch, guia de voz, redução do vento
- Nível de bateria no ícone da bandeja, alerta em 20%, iniciar com o Windows
- **Inglês, francês e português (Brasil)**: segue o idioma de exibição do Windows, ou escolha em Aplicativo
- Popup nativo do Windows 11 em WinUI 3 (Acrylic, tema claro/escuro); janela principal em HTML/CSS via WebView2
- Ferramenta de linha de comando `xm4` para scripts

## Instalação

Baixe `Xm4Control.exe` nas [Releases](https://github.com/ilyaszk/xm4-control/releases) e execute.
Nada mais a instalar: o exe já traz o .NET, e a janela principal usa WebView2 (já vem no Windows 11).
Na primeira execução, o SmartScreen pode mostrar “O Windows protegeu seu PC” (o exe não é assinado):
*Mais informações > Executar assim mesmo*.

Emparelhe o fone em *Configurações > Bluetooth e dispositivos*; o app conecta sozinho quando o fone está
ligado. No Windows 11, ícones novos ficam na área oculta (seta `^`): para mantê-lo visível, vá em
*Configurações > Personalização > Barra de tarefas > Outros ícones da bandeja do sistema*.

## Uso

- **Clique** no ícone (bateria com a carga do fone; vermelho em 20% ou menos; vazio e apagado se
  desconectado): popup rápido. **Clique duplo**: janela principal.
  **Clique direito**: menu (modos, microfone, configurações, sair).
- **Abrir o exe de novo** (menu Iniciar, clique duplo) abre a janela principal do app que já está rodando.
- Fechar a janela principal libera memória; o app continua na bandeja.
- `Xm4Control.exe --log` grava as frames com o fone em `%LOCALAPPDATA%\Xm4Control\trace.log`.
- **Idioma**: segue o idioma do Windows (francês / português se o Windows estiver nesse idioma, senão inglês);
  *Aplicativo > Idioma* troca na hora.

**Linha de comando** (`xm4.exe`, também nas Releases; no idioma de exibição do Windows):

```text
xm4 status                 status do fone
xm4 nc                     cancelamento de ruído
xm4 ambient [1-20] [voice] som ambiente (nível, foco na voz)
xm4 wind | off             redução do vento / desligado
xm4 eq BassBoost           predefinição do equalizador
xm4 dsee|s2c|pause|autooff|touch|voice on|off
xm4 mic off                estéreo sem o mic do fone (mic on para voltar)
xm4 list                   dispositivos Bluetooth emparelhados
xm4 raw 6602 -v            debug: payload bruto, -v mostra as frames
```

O fone aceita só uma conexão de controle por PC: com o app aberto, a CLI não conecta nele
(exceto `xm4 mic` e `xm4 list`, que passam pelo Windows).

## Licença

MIT — veja [LICENSE](LICENSE). Software independente, não afiliado à Sony.

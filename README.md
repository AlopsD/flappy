# 🐦 Flappy Bird — Python/Pygame

Clone do Flappy Bird desenvolvido em Python com Pygame, com foco em arquitetura orientada a objetos, persistência de dados e progressão de dificuldade por níveis.

---

## 🎮 Funcionalidades

- Física de voo com gravidade e impulso
- Colisão por máscara de pixel (mask collision) para precisão real
- Sistema de vidas — o jogador aguenta mais de um erro antes de perder
- Multiplicador de score crescente conforme o desempenho
- Progressão por múltiplos níveis com dificuldade escalada
- Rotação do personagem de acordo com a velocidade vertical
- Persistência de pontuação com **SQLite** (highscore salvo localmente)

---

## 🏗️ Arquitetura

O projeto segue um design orientado a objetos com responsabilidades bem separadas:

```
├── Entity           # Classe base para todos os objetos do jogo
├── Entity_Mediator  # Gerencia comunicação entre entidades (colisões, eventos)
├── Entity_Factory   # Instancia e recicla entidades (obstáculos, partículas)
├── Player           # Lógica do jogador: física, animação, vidas
├── Obstacle         # Geração e movimento dos canos
└── Level            # Controle de dificuldade e progressão de fases
```

---

## 🛠️ Tecnologias

- **Python 3.x**
- **Pygame** — renderização, input e loop de jogo
- **SQLite3** — persistência de highscore (embutido no Python)

---

## ▶️ Como rodar

```bash
# Clone o repositório
git clone https://github.com/AlopsD/flappy.git
cd flappy

# Instale a dependência
pip install pygame

# Execute o jogo
python main.py
```

---

## 🕹️ Controles

| Tecla P1, P2| Ação |
|-------|------|
| `w` ou `↑` | Voar / Impulso |
| `d` ou `→` | Direira |
| `a` ou `←` | Esquerda |
| `Esc` | Pausar / Sair |

---

## 📁 Estrutura do projeto

```
flappy/
├── main.py          # Ponto de entrada e game loop
├── base/        # Classes de entidade
├── assets/          # Sprites e sons
└── db/              # Banco de dados SQLite com highscores
```

---

## 📌 Sobre

Projeto desenvolvido como exercício de arquitetura de jogos em Python, explorando padrões como Mediator e Factory aplicados ao contexto de game dev com Pygame.

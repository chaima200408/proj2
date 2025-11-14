# gui.py
import pygame
from constants import BOARD_SIZE, CELL_SIZE, WIDTH, HEIGHT, FPS

class GUI:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("AI Knight's Tour - Genetic Algorithm")
        self.clock = pygame.time.Clock()

        # Polices modernes
        self.font = pygame.font.SysFont("Arial", 26, bold=True)
        self.small_font = pygame.font.SysFont("Arial", 18)

        # Palette de couleurs vives, harmonieuses et modernes
        self.colors = {
            "bg": (15, 20, 30),                # Bleu nuit profond
            "dark_square": (50, 60, 80),       # Bleu foncé doux
            "light_square": (80, 100, 120),    # Bleu clair doux
            "visited_start": (0, 200, 255),    # Cyan vif
            "visited_end": (255, 100, 200),    # Rose fluo
            "current": (255, 215, 0),          # Doré vif
            "text": (240, 240, 250),           # Blanc lumineux
            "button_idle": (100, 200, 100),    # Vert fluo doux
            "button_hover": (120, 230, 120),   # Vert fluo clair
            "button_text": (255, 255, 255),
            "border": (100, 180, 255),         # Bleu clair
            "info_bg": (30, 40, 60, 200),      # Fond info transparent
        }

    def draw_board(self, path):
        # Fond avec dégradé doux
        for y in range(HEIGHT):
            ratio = y / HEIGHT
            r = int(15 * (1 - ratio) + 10 * ratio)
            g = int(20 * (1 - ratio) + 20 * ratio)
            b = int(30 * (1 - ratio) + 40 * ratio)
            pygame.draw.line(self.screen, (r, g, b), (0, y), (WIDTH, y))

        # Dessiner l'échiquier avec bordures lumineuses
        for row in range(BOARD_SIZE):
            for col in range(BOARD_SIZE):
                color = self.colors["light_square"] if (row + col) % 2 == 0 else self.colors["dark_square"]
                rect = pygame.Rect(col * CELL_SIZE, row * CELL_SIZE, CELL_SIZE, CELL_SIZE)
                pygame.draw.rect(self.screen, color, rect)
                pygame.draw.rect(self.screen, self.colors["border"], rect, 1)

        # Dessiner le chemin du cavalier avec un dégradé fluide
        total_steps = len(path)
        if total_steps > 0:
            for i, (x, y) in enumerate(path):
                ratio = i / max(total_steps - 1, 1)
                r = int(self.colors["visited_start"][0] * (1 - ratio) + self.colors["visited_end"][0] * ratio)
                g = int(self.colors["visited_start"][1] * (1 - ratio) + self.colors["visited_end"][1] * ratio)
                b = int(self.colors["visited_start"][2] * (1 - ratio) + self.colors["visited_end"][2] * ratio)
                color = (r, g, b)

                center_x = y * CELL_SIZE + CELL_SIZE // 2
                center_y = x * CELL_SIZE + CELL_SIZE // 2

                pygame.draw.circle(self.screen, color, (center_x, center_y), 12)
                # Numéro en noir pour contraste
                if total_steps <= 32 or i % 4 == 0:
                    text = self.small_font.render(str(i + 1), True, (20, 20, 30))
                    self.screen.blit(text, (center_x - 6, center_y - 9))

        # Dessiner le cavalier à la dernière position (doré, très visible)
        if path:
            x, y = path[-1]
            center_x = y * CELL_SIZE + CELL_SIZE // 2
            center_y = x * CELL_SIZE + CELL_SIZE // 2

            # Cercle doré
            pygame.draw.circle(self.screen, self.colors["current"], (center_x, center_y), 16)
            # Cercle blanc au centre
            pygame.draw.circle(self.screen, (240, 240, 240), (center_x, center_y), 8)

    def draw_info(self, generation, best_fitness, status):
        # Zone d'information avec transparence
        info_surface = pygame.Surface((WIDTH - 20, 90), pygame.SRCALPHA)
        info_surface.fill(self.colors["info_bg"])
        self.screen.blit(info_surface, (10, HEIGHT - 100))

        y_offset = HEIGHT - 90
        info_text = [
            f"🔄 Génération: {generation}",
            f"🎯 Fitness: {best_fitness}/64",
            f"📍 Statut: {status}"
        ]
        for i, text in enumerate(info_text):
            rendered = self.font.render(text, True, self.colors["text"])
            self.screen.blit(rendered, (20, y_offset + i * 30))

    def draw_buttons(self, mouse_pos):
        button_rect = pygame.Rect(WIDTH - 150, HEIGHT - 50, 140, 40)
        color = self.colors["button_hover"] if button_rect.collidepoint(mouse_pos) else self.colors["button_idle"]

        pygame.draw.rect(self.screen, color, button_rect, border_radius=10)
        pygame.draw.rect(self.screen, self.colors["border"], button_rect, 2, border_radius=10)

        start_text = self.font.render("🚀 Lancer AG", True, self.colors["button_text"])
        self.screen.blit(start_text, (WIDTH - 145, HEIGHT - 42))

    def is_button_clicked(self, pos):
        button_rect = pygame.Rect(WIDTH - 150, HEIGHT - 50, 140, 40)
        return button_rect.collidepoint(pos)

    def update_display(self):
        pygame.display.flip()
        self.clock.tick(FPS)
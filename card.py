
import pygame
import os

from settings import *


class Card:

    def __init__(self, x, y, width, height, name, emoji):

        self.rect = pygame.Rect(x, y, width, height)

        self.name = name
        self.emoji = emoji

        self.opened = False
        self.matched = False

        self.scale = 1.0
        self.target_scale = 1.0
        self.animating = False

        self.image = None

        # Load card image if available
        image_path = os.path.join(
            os.path.dirname(__file__),
            "assets",
            "cards",
            name + ".png"
        )

        if os.path.exists(image_path):

            try:
                self.image = pygame.image.load(
                    image_path
                ).convert_alpha()

            except pygame.error:
                self.image = None

    def flip(self):

        if not self.opened and not self.matched:

            self.opened = True
            self.target_scale = 0
            self.animating = True

    def hide(self):

        if not self.matched:

            self.opened = False
            self.target_scale = 0
            self.animating = True

    def update(self):

        if not self.animating:
            return

        if self.scale > self.target_scale:

            self.scale -= FLIP_SPEED

        elif self.scale < self.target_scale:

            self.scale += FLIP_SPEED

        if self.scale <= 0.05:

            self.scale = 0.05
            self.target_scale = 1.0

        if self.scale >= 1.0:

            self.scale = 1.0
            self.animating = False

    def draw(self, screen):

        width = int(self.rect.width * self.scale)

        if width < 2:
            return

        current_rect = pygame.Rect(
            self.rect.centerx - width // 2,
            self.rect.y,
            width,
            self.rect.height
        )

        if self.opened or self.matched:

            color = GREEN if self.matched else LIGHT_PINK

            pygame.draw.rect(
                screen,
                color,
                current_rect,
                border_radius=12
            )

            pygame.draw.rect(
                screen,
                WHITE,
                current_rect,
                3,
                border_radius=12
            )

            if self.image:

                image_width = max(1, width - 12)
                image_height = max(1, self.rect.height - 12)

                image = pygame.transform.smoothscale(
                    self.image,
                    (image_width, image_height)
                )

                screen.blit(
                    image,
                    image.get_rect(center=current_rect.center)
                )

            else:

                emoji_size = max(
                    16,
                    min(self.rect.width, self.rect.height) // 2
                )

                emoji_font = pygame.font.SysFont(
                    "segoeuiemoji",
                    emoji_size
                )

                emoji_image = emoji_font.render(
                    self.emoji,
                    True,
                    BLACK
                )

                screen.blit(
                    emoji_image,
                    emoji_image.get_rect(
                        center=current_rect.center
                    )
                )

        else:

            pygame.draw.rect(
                screen,
                PURPLE,
                current_rect,
                border_radius=12
            )

            pygame.draw.rect(
                screen,
                PINK,
                current_rect,
                3,
                border_radius=12
            )

            star_font = pygame.font.SysFont(
                "segoeui",
                max(14, width // 3),
                bold=True
            )

            star = star_font.render(
                "?",
                True,
                LIGHT_PINK
            )

            screen.blit(
                star,
                star.get_rect(center=current_rect.center)
            )

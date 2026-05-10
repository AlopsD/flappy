
import pygame.time
from base.const import ENTITY_SCORE, INVENCIBLE
from base.obstacle import Obstacle
from base.entity import Entity
from base.player import Player


class Entity_Mediator:

    @staticmethod
    def __verify_collision_window(ent : Entity):
        if isinstance(ent, Obstacle):
            if ent.rect.right < 0:
                ent.health = 0
        if isinstance(ent, Player):
            if ent.rect.bottom > 500:
                ent.health = 0

    @staticmethod
    def __verify_pass_obstacle(entity_list: list):
        player_list = [e for e in entity_list if isinstance(e, Player)]
        obstacle = [e for e in entity_list if isinstance(e, Obstacle)]

        for obs in obstacle:
            if obs.scored:
                continue
            for player in player_list:
                if player.rect.left > obs.rect.right: # pass the wall gap
                    multiplier = 1 + (player.obstacles_passed * 0.1)
                    multiplier = min(multiplier, 3.0)
                    player.score += int((ENTITY_SCORE['wall1'] / 2)* multiplier)
                    player.obstacles_passed += 1
                    obs.scored = True

    @staticmethod
    def __verify_collision_entity(ent_um, ent_dois):
        valid_collision = False
        if isinstance(ent_um, Obstacle) and  isinstance(ent_dois, Player):
            valid_collision = True

        elif isinstance(ent_um, Player) and isinstance(ent_dois, Obstacle):
            valid_collision = True


        if valid_collision:
            offset = (ent_dois.rect.left - ent_um.rect.left, ent_dois.rect.top - ent_um.rect.top)

            if ent_um.mask.overlap(ent_dois.mask, offset):
                now = pygame.time.get_ticks()
                player = ent_um if isinstance(ent_um, Player) else ent_dois

                if now < player.invincible_until:
                    return

                ent_um.health -= ent_dois.damage
                ent_dois.health -= ent_um.damage
                ent_um.last_damage = ent_dois.name
                ent_dois.last_damage = ent_um.name

                player.invincible_until = now + INVENCIBLE
                player.obstacles_passed = 0 #reset multiplier
                pass

    @staticmethod
    def verify_collision(entity_list: list(Entity)):
        for i in range(len(entity_list)):
            entity_um = entity_list[i]
            Entity_Mediator.__verify_collision_window(entity_um)
            for j in range(len(entity_list)):
                entity_dois = entity_list[j]
                Entity_Mediator.__verify_collision_entity(entity_um, entity_dois)
        Entity_Mediator.__verify_pass_obstacle(entity_list)

    @staticmethod
    def verify_health(entity_list : list(Entity)):
        for  ent in entity_list:
            if ent.health <= 0:
                entity_list.remove(ent)
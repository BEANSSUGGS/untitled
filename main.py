# 🎵 Background music
music.play_melody("C D E F G A B C5", 120)

# 🧍 Player setup
player = sprites.create(img("""
    . . . . . . . . . . . . . . . .
    . . . . . . f f f f . . . . . .
    . . . . f f f 2 2 f f f . . . .
    . . . f f f 2 2 2 2 f f f . . .
    . . . f f 2 2 2 2 2 2 f f . . .
    . . . f 2 2 2 2 2 2 2 2 f . . .
    . . . f 2 2 2 2 2 2 2 2 f . . .
    . . . f 2 2 2 2 2 2 2 2 f . . .
    . . . f f 2 2 2 2 2 2 f f . . .
    . . . f f f 2 2 2 2 f f f . . .
    . . . . f f f f f f f f . . . .
    . . . . . f f f f f f . . . . .
    . . . . . . f f f f . . . . . .
    . . . . . . . f f . . . . . . .
    . . . . . . . . . . . . . . . .
"""), SpriteKind.player
controller.move_sprite(player)
player.set_stay_in_screen(True)

# 🔫 Shooting
def shoot():
    projectile = sprites.create_projectile_from_sprite(img("""
        . . 2 2 . .
        . 2 2 2 2 .
        . 2 2 2 2 .
        . . 2 2 . .
    """), player, 0, -100)
    music.pew_pew.play()
controller.A.on_event(ControllerButtonEvent.PRESSED, shoot)

# 👾 Enemy spawning
def spawn_enemy():
    speed = 50 + info.score() * 2
    enemy = sprites.create(img("""
        . . . . . . . . . . . . . . . .
        . . . . . . f f f f . . . . . .
        . . . . f f f 1 1 f f f . . . .
        . . . f f f 1 1 1 1 f f f . . .
        . . . f f 1 1 1 1 1 1 f f . . .
        . . . f 1 1 1 1 1 1 1 1 f . . .
        . . . f 1 1 1 1 1 1 1 1 f . . .
        . . . f f 1 1 1 1 1 1 f f . . .
        . . . f f f 1 1 1 1 f f f . . .
        . . . . f f f f f f f f . . . .
        . . . . . f f f f f f . . . . .
        . . . . . . f f f f . . . . . .
        . . . . . . . f f . . . . . . .
        . . . . . . . . . . . . . . . .
    """), SpriteKind.enemy)
    enemy.set_position(randint(10, screen.width - 10), 0)
    enemy.set_velocity(0, speed)
game.on_update_interval(1000, spawn_enemy)

# 💥 Destroy enemies on hit
def on_hit(projectile, enemy):
    projectile.destroy()
    enemy.destroy(effects.fire, 100)
    music.zapped.play()
    info.change_score_by(1)
sprites.on_overlap(SpriteKind.projectile, SpriteKind.enemy, on_hit)

# 💀 Player hit by enemy
def on_player_hit(player, enemy):
    enemy.destroy()
    info.change_life_by(-1)
    if info.life() <= 0:
        game.over(False, effects.dissolve)
sprites.on_overlap(SpriteKind.player, SpriteKind.enemy, on_player_hit)

# 👑 Boss enemy at score 20
boss_spawned = False
def spawn_boss():
    global boss_spawned
    if info.score() >= 20 and not boss_spawned:
        boss = sprites.create(img("""
            . . . f f f f f f f f f . . .
            . . f f 1 1 1 1 1 1 f f f . .
            . f f 1 1 1 1 1 1 1 1 f f f .
            . f 1 1 1 1 1 1 1 1 1 1 f f .
            . f 1 1 1 1 1 1 1 1 1 1 1 f .
            . f f 1 1 1 1 1 1 1 1 1 f f .
            . . f f f f f f f f f f f . .
        """), SpriteKind.enemy)
        boss.set_position(screen.width // 2, 0)
        boss.set_velocity(0, 30)
        boss_spawned = True
game.on_update_interval(500, spawn_boss)

# 🧠 Game state
info.set_score(0)
info.set_life(3)

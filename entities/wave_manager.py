from entities.enemy import Enemy

class WaveManager:
    def __init__(self):
        self.wave_number = 0
        self.enemies = []
        self.spawn_timer = 0

    def start_wave(self, path):
        self.wave_number += 1
        self.spawn_count = 10 + self.wave_number * 2  # càng về sau càng khó
        self.path = path

    def update(self):
        if self.spawn_count > 0:
            self.spawn_timer += 1
            if self.spawn_timer >= 40:
                self.spawn_timer = 0
                self.enemies.append(Enemy(self.path, speed=0.1, hp=50 + self.wave_number*10))
                self.spawn_count -= 1

        for e in self.enemies:
            result = e.update()
            if result == "GOAL":
                yield "GOAL"

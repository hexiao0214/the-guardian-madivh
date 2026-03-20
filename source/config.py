__author__ = "guardian_team"

import os
import json


class Config:
    """Global configuration manager with cold load support."""

    CONFIG_FILE = "config.json"
    _instance = None
    _config = None
    _file_path = None

    DEFAULT_CONFIG = {
        "version": 1,
        "game": {"fps": 60, "screen_width": 800, "screen_height": 600},
        "enemy": {
            "walk_speed": 0.5,
            "walk_interval": 70,
            "start_x": 850,
            "losthead_survival_time": 3000,
        },
        "creature": {
            "health": 5,
            "stone_golem_health": 30,
            "produce_energy_interval": 7000,
            "energy_live_time": 7000,
            "energy_value": 25,
            "fire_blast": {"explode_y_range": 1, "explode_x_range": 3},
            "lava_burst": {"explode_y_range": 0, "explode_x_range": 5},
            "mine_trap": {"explode_x_range": 1},
        },
        "projectile": {"speed": 4, "damage_normal": 1, "explode_time": 500},
        "debug": {"enabled": False, "log_to_file": False},
    }

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Config, cls).__new__(cls)
        return cls._instance

    def __init__(self):
        if self._config is None:
            self._load()

    def _get_config_path(self):
        if self._file_path is None:
            base_dir = os.path.dirname(os.path.dirname(__file__))
            self._file_path = os.path.join(base_dir, self.CONFIG_FILE)
        return self._file_path

    def _load(self):
        config_path = self._get_config_path()

        try:
            if os.path.exists(config_path):
                with open(config_path, "r", encoding="utf-8") as f:
                    loaded_config = json.load(f)
                self._config = self._merge_defaults(loaded_config)
                if self._config.get("version", 1) < self.DEFAULT_CONFIG["version"]:
                    self._config = self._migrate(self._config)
            else:
                self._config = self.DEFAULT_CONFIG.copy()
                self.save()
        except (json.JSONDecodeError, IOError):
            self._config = self.DEFAULT_CONFIG.copy()

    def _merge_defaults(self, loaded_config):
        merged = self.DEFAULT_CONFIG.copy()

        def merge_dict(base, loaded):
            for key, value in loaded.items():
                if (
                    key in base
                    and isinstance(base[key], dict)
                    and isinstance(value, dict)
                ):
                    merge_dict(base[key], value)
                else:
                    base[key] = value

        merge_dict(merged, loaded_config)
        return merged

    def _migrate(self, config):
        config["version"] = self.DEFAULT_CONFIG["version"]
        return config

    def save(self):
        config_path = self._get_config_path()
        try:
            with open(config_path, "w", encoding="utf-8") as f:
                json.dump(self._config, f, indent=4, ensure_ascii=False)
        except IOError:
            pass

    def reload(self):
        self._load()

    def get(self, key_path, default=None):
        keys = key_path.split(".")
        value = self._config

        for key in keys:
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default

        return value

    def set(self, key_path, value):
        keys = key_path.split(".")
        config = self._config

        for key in keys[:-1]:
            if key not in config:
                config[key] = {}
            config = config[key]

        config[keys[-1]] = value

    @property
    def fps(self):
        return self._config["game"]["fps"]

    @fps.setter
    def fps(self, value):
        self._config["game"]["fps"] = value

    @property
    def screen_width(self):
        return self._config["game"]["screen_width"]

    @property
    def screen_height(self):
        return self._config["game"]["screen_height"]

    @property
    def enemy_walk_interval(self):
        return self._config["enemy"]["walk_interval"]

    @property
    def enemy_start_x(self):
        return self._config["enemy"]["start_x"]

    @property
    def losthead_survival_time(self):
        return self._config["enemy"]["losthead_survival_time"]

    @property
    def creature_health(self):
        return self._config["creature"]["health"]

    @property
    def produce_energy_interval(self):
        return self._config["creature"]["produce_energy_interval"]

    @property
    def energy_value(self):
        return self._config["creature"]["energy_value"]

    @property
    def fire_blast_explode_y_range(self):
        return self._config["creature"]["fire_blast"]["explode_y_range"]

    @property
    def fire_blast_explode_x_range(self):
        return self._config["creature"]["fire_blast"]["explode_x_range"]

    @property
    def lava_burst_explode_y_range(self):
        return self._config["creature"]["lava_burst"]["explode_y_range"]

    @property
    def lava_burst_explode_x_range(self):
        return self._config["creature"]["lava_burst"]["explode_x_range"]

    @property
    def mine_trap_explode_x_range(self):
        return self._config["creature"]["mine_trap"]["explode_x_range"]

    @property
    def projectile_speed(self):
        return self._config["projectile"]["speed"]

    @property
    def projectile_damage(self):
        return self._config["projectile"]["damage_normal"]

    @property
    def debug_enabled(self):
        return self._config["debug"]["enabled"]


_config = None


def get_config():
    global _config
    if _config is None:
        _config = Config()
    return _config


def reload_config():
    global _config
    if _config is not None:
        _config.reload()

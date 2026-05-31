from enum import Enum
from dataclasses import dataclass


# ---------------------------------------------------------------------------- #
class MoveName(Enum):
    EMBER = 1
    WATER_GUN = 2
    THUNDERSHOCK = 3
    VINE_WHIP = 4

@dataclass(frozen=True)
class Move:
    name: str
    damage: float
    accuracy: float
    pp: int
    
MOVE_MAP = {
    MoveName.EMBER: Move("Ember", 25, 100, 2),
    MoveName.WATER_GUN: Move("Water Gun", 25, 100, 2),
    MoveName.THUNDERSHOCK: Move("Thundershock", 12.5, 100, 4),
    MoveName.VINE_WHIP: Move("Vine Whip", 15, 100, 4),
}

# ---------------------------------------------------------------------------- #
class PokemonName(Enum):
    UNKNOWN = 0
    BULBASAUR = 1
    CHARMANDER = 2
    SQUIRTLE = 3
    PIKACHU = 4


class PokemonType(Enum):
    UNKNOWN = 0
    GRASS = 1
    FIRE = 2
    WATER = 3
    ELECTRIC = 4


class PokemonStatus(Enum):
    HEALTHY = 1
    POISONED = 2
    PARALYZED = 3
    BURNED = 4
    FAINTED = 5


class Pokemon:
    def __init__(self, name: PokemonName, level: int, type: PokemonType, moves: list):
        self._name = name
        self._level = level
        self._type = type
        self._moves = moves
        self._hp = 100
        self._status = PokemonStatus.HEALTHY

    def __repr__(self):
        move_names = [m.name for m in self._moves]
        return f"Pokemon(name={self._name.name}, level={self._level}, type={self._type.name}, moves={move_names}, hp={self._hp}, status={self._status})"


# ---------------------------------------------------------------------------- #
class PokemonFactory:
    _POKEMON_NAME_TO_TYPE = {
        PokemonName.CHARMANDER: PokemonType.FIRE,
        PokemonName.BULBASAUR: PokemonType.GRASS,
        PokemonName.SQUIRTLE: PokemonType.WATER,
        PokemonName.PIKACHU: PokemonType.ELECTRIC
    }

    _POKEMON_NAME_TO_DEFAULT_MOVES = {
        PokemonName.CHARMANDER: [MoveName.EMBER],
        PokemonName.SQUIRTLE: [MoveName.WATER_GUN],
        PokemonName.BULBASAUR: [MoveName.VINE_WHIP],
        PokemonName.PIKACHU: [MoveName.THUNDERSHOCK]
    }

    def __init__(self):
        pass

    @classmethod
    def from_name(cls, name: PokemonName, level: int):
        return Pokemon(name, level, PokemonFactory._POKEMON_NAME_TO_TYPE[name], PokemonFactory._POKEMON_NAME_TO_DEFAULT_MOVES[name])


# ---------------------------------------------------------------------------- #
class PokemonTrainer:
    def __init__(self, name: str, pokemons: list[Pokemon]):
        if not name:
            raise ValueError("Pokemon Trainer must have a non-empty name")
        self.name = name
        L = len(pokemons)
        if not 1 <= L <= 6:
            raise ValueError("All pokemon trainers must have between 1 and 6 pokemons. Invalid value {L}.")
        self.pokemons = pokemons

    def __repr__(self):
        return f"PokemonTrainer(name={self.name}, pokemons={self.pokemons})"


# ---------------------------------------------------------------------------- #
class BattleStatus(Enum):
    NOT_STARTED = 1
    IN_PROGRESS = 2
    FINISHED = 3


class PokemonBattle:
    def __init__(self, trainer1: PokemonTrainer, trainer2: PokemonTrainer):
        if trainer1 == trainer2:
            raise ValueError(f"Player {trainer1.name} cannot battle against themselves in battle.")
        self.status = BattleStatus.NOT_STARTED
        self.trainer1 = trainer1
        self.trainer2 = trainer2

    def __repr__(self) -> str:
        return f"PokemonBattle(status={self.status}, trainer1={self.trainer1}, trainer2={self.trainer2})"


# ---------------------------------------------------------------------------- #
if __name__ == "__main__":
    pikachu = PokemonFactory.from_name(PokemonName.PIKACHU, level=25)
    bulbasaur = PokemonFactory.from_name(PokemonName.BULBASAUR, level = 18)
    ash = PokemonTrainer("Ash", [pikachu, bulbasaur])
    print(ash, "\n")

    squirtle = PokemonFactory.from_name(PokemonName.SQUIRTLE, level=23)
    charmander = PokemonFactory.from_name(PokemonName.CHARMANDER, level=20)
    gary = PokemonTrainer("Gary", [squirtle, charmander])
    print(gary, "\n")

    battle = PokemonBattle(ash, gary)
    print(battle, "\n")
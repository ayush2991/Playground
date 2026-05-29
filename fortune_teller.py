from dataclasses import dataclass
from enum import Enum, auto
import random
from datetime import datetime

class Zodiac(Enum):
    LIBRA = auto()
    ARIES = auto()
    VIRGO = auto()
    SCORPION = auto()

@dataclass(frozen=True)
class Fortune:
    subject: str
    text: str
    datetime: datetime

class FortuneTeller:
    _FORTUNES = [
        "You will have a great year!",
        "You will have a lousy day.",
        "No man an island."
    ]

    def __init__(self) -> None:
        pass

    def get_fortune(self, zodiac: Zodiac) -> Fortune:
        fortune = Fortune(subject=f"hello {zodiac.name}", text=random.choice(self._FORTUNES), datetime=datetime.now())
        return fortune
    
if __name__ == "__main__":
    fortune_teller = FortuneTeller()
    print(fortune_teller.get_fortune(Zodiac.LIBRA))
    print(fortune_teller.get_fortune(Zodiac.VIRGO))
    print(fortune_teller.get_fortune(Zodiac.ARIES))
    print(fortune_teller.get_fortune(Zodiac.LIBRA))
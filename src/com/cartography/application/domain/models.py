from typing import List
from dataclasses import dataclass, field

@dataclass
class Map:
    id: str
    name:str
    continents: List[Continent]

@dataclass
class Continent:
    id: str
    name: str
    regions: List[Region]

@dataclass
class Region:
    id: str
    name: str
    cities: List[City]
    
@dataclass
class City:
    id: str
    name: str

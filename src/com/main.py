from pathlib import Path

from .profile.application.domain.models import PlayerProfile
from .profile.infrastructure.adapters.outputs.repository import JsonPersistenceAdapter
from .cartography.application.domain.models import Map, Continent, Region, City
from .cartography.infrastructure.adapters.outputs.repository import JsonCartographyAdapter


def main():
    profile_file  = Path("profile.json")
    profile_db  = JsonPersistenceAdapter(profile_file)
    
    profile = PlayerProfile("test", "Test", "Human", "Warrior", 1, 0, [], [])
    profile_db.create_player_profile(profile)
    
    map_file  = Path("maps.json")
    map_db  = JsonCartographyAdapter(map_file)
    
    city1 = City(id="city1", name="Ville 1")
    city2 = City(id="city2", name="Ville 2")

    region1 = Region(id="region1", name="Région 1", cities=[city1, city2])
    continent1 = Continent(id="continent1", name="Continent 1", regions=[region1])
    map1 = Map(id="map1", name="Carte du monde", continents=[continent1])
    map_db.create_map(map1)
    

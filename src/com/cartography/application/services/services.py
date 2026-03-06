from typing import Optional, List

from ..domain.models import Map, Continent, Region, City
from ..ports.outputs.persistence import PersistenceFacade


class CartographieService:

    def __init__(self, repository: PersistenceFacade):
        self.__repository: PersistenceFacade = repository

    def create_map(self, map: Map):
        self.__repository.create_map(map)

    def find_map_by_id(self, map_id: str) -> Optional[Map]:
        return self.__repository.find_map_by_id(map_id)

    def find_all_maps(self) -> List[Map]:
        return self.__repository.find_all_maps()

    def update_map(self, map: Map):
        self.__repository.update_map(map)

    def delete_map(self, map_id: str):
        self.__repository.delete_map(map_id)

    def create_continent(self, continent: Continent):
        self.__repository.create_continent(continent)

    def find_continent_by_id(self, continent_id: str) -> Optional[Continent]:
        return self.__repository.find_continent_by_id(continent_id)

    def find_all_continents(self) -> List[Continent]:
        return self.__repository.find_all_continents()

    def update_continent(self, continent: Continent):
        self.__repository.update_continent(continent)

    def delete_continent(self, continent_id: str):
        self.__repository.delete_continent(continent_id)

    def create_region(self, region: Region):
        self.__repository.create_region(region)

    def find_region_by_id(self, region_id: str) -> Optional[Region]:
        return self.__repository.find_region_by_id(region_id)

    def find_all_regions(self) -> List[Region]:
        return self.__repository.find_all_regions()

    def update_region(self, region: Region):
        self.__repository.update_region(region)

    def delete_region(self, region_id: str):
        self.__repository.delete_region(region_id)

    def create_city(self, city: City):
        self.__repository.create_city(city)

    def find_city_by_id(self, city_id: str) -> Optional[City]:
        return self.__repository.find_city_by_id(city_id)

    def find_all_cities(self) -> List[City]:
        return self.__repository.find_all_cities()

    def update_city(self, city: City):
        self.__repository.update_city(city)

    def delete_city(self, city_id: str):
        self.__repository.delete_city(city_id)
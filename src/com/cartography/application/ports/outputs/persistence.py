from typing import Protocol, Optional, List
from abc import abstractmethod

from ...domain.models import Map, Continent, Region, City

class PersistenceFacade(Protocol):
    
    @abstractmethod
    def create_map(self, map: Map):
        raise NotImplementedError()
    
    @abstractmethod
    def create_continent(self, continent: Continent):
        raise NotImplementedError()
    
    @abstractmethod
    def create_region(self, region: Region):
        raise NotImplementedError()
    
    @abstractmethod
    def create_city(self, city: City):
        raise NotImplementedError()
    
    @abstractmethod
    def find_map_by_id(map_id: str) -> Optional[Continent]:
        raise NotImplementedError()
    
    @abstractmethod
    def find_continent_by_id(continent_id: str) -> Optional[Continent]:
        raise NotImplementedError()
    
    @abstractmethod
    def find_region_by_id(region_id: str) -> Optional[Region]:
        raise NotImplementedError()
    
    @abstractmethod
    def find_city_by_id(city_id: str) -> Optional[City]:
        raise NotImplementedError()
    
    @abstractmethod
    def find_all_maps(self) -> List[Map]:
        raise NotImplementedError()

    @abstractmethod
    def find_all_continents(self) -> List[Continent]:
        raise NotImplementedError()

    @abstractmethod
    def find_all_regions(self) -> List[Region]:
        raise NotImplementedError()

    @abstractmethod
    def find_all_cities(self) -> List[City]:
        raise NotImplementedError()
    
    @abstractmethod
    def update_map(self, map: Map):
        raise NotImplementedError()

    @abstractmethod
    def update_continent(self, continent: Continent):
        raise NotImplementedError()

    @abstractmethod
    def update_region(self, region: Region):
        raise NotImplementedError()

    @abstractmethod
    def update_city(self, city: City):
        raise NotImplementedError()

    @abstractmethod
    def delete_map(self, map_id: str):
        raise NotImplementedError()

    @abstractmethod
    def delete_continent(self, continent_id: str):
        raise NotImplementedError()

    @abstractmethod
    def delete_region(self, region_id: str):
        raise NotImplementedError()

    @abstractmethod
    def delete_city(self, city_id: str):
        raise NotImplementedError()
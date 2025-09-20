import logging

from BaseClasses import Item, ItemClassification, Region, Location
from worlds.AutoWorld import World
from worlds.archilan.options import ArchiLANOptions

logger = logging.getLogger(__name__)

GAME_NAME = "ArchiLAN"

items_template = {
    "Token": {
        "id": 1001,
        "classification": ItemClassification.progression
    },
}

locations_template = {}


class APGOWorld(World):
    game = GAME_NAME
    options_dataclass = ArchiLANOptions
    options: ArchiLANOptions
    item_name_to_id = {name: data["id"] for name, data in items_template.items()}
    location_name_to_id = {name: data["id"] for name, data in locations_template.items()}

    def create_items(self) -> None:
        for i in range(self.options.number_of_tokens_in_pool.value):
            self.multiworld.itempool.append(self.create_item("Token"))

    def create_item(self, name: str) -> Item:
        if name not in items_template:
            raise RuntimeError('Unknown item name')

        item = items_template[name]

        return Item(name, item["classification"], item["id"], self.player)

    def create_location(self, name: str, region: Region) -> Location:
        if name not in locations_template:
            raise RuntimeError('Unknown location name')

        location = locations_template[name]

        return Location(self.player, name, location["id"], region)

    def create_regions(self) -> None:
        menu_region = Region("Menu", self.player, self.multiworld)

        for location_name in locations_template.keys():
            location = self.create_location(location_name, menu_region)
            menu_region.locations.append(location)

        self.multiworld.regions.append(menu_region)

    def set_rules(self) -> None:
        self.multiworld.completion_condition[self.player] = \
            lambda state: state.has("Token", self.player, min(self.options.number_of_tokens_to_win.value,
                                                              self.options.number_of_tokens_in_pool.value)
                                    )

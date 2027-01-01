# Generated from: https://github.com/qbittorrent/qBittorrent/blob/ea8fd36b2d524dec6d4d6735f7bb024a508f6347/src/searchengine/nova3/nova2.py
# Commit: ea8fd36b2d524dec6d4d6735f7bb024a508f6347
# Date: 2026-12-14 19:10:37 +0800

import abc
from _typeshed import Incomplete
from abc import ABC, abstractmethod

Category: Incomplete
EngineModuleName = str

class Engine(ABC, metaclass=abc.ABCMeta):
    name: str
    url: str
    supported_categories: dict[str, str]
    @abstractmethod
    def search(self, query: str, category: str = ...) -> None: ...

from __future__ import annotations

import logging
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Book:
    title: str
    author: str
    year: str


class LibraryInterface(ABC):
    @abstractmethod
    def add_book(self, book: Book) -> None:
        pass

    @abstractmethod
    def remove_book(self, title: str) -> bool:
        pass

    @abstractmethod
    def list_books(self) -> List[Book]:
        pass


class Library(LibraryInterface):
    def __init__(self) -> None:
        self._books: List[Book] = []

    def add_book(self, book: Book) -> None:
        self._books.append(book)

    def remove_book(self, title: str) -> bool:
        for i, book in enumerate(self._books):
            if book.title == title:
                del self._books[i]
                return True
        return False

    def list_books(self) -> List[Book]:
        return list(self._books)


class LibraryManager:
    def __init__(self, library: LibraryInterface) -> None:
        self._library = library

    def add_book(self, title: str, author: str, year: str) -> None:
        book = Book(title=title, author=author, year=year)
        self._library.add_book(book)

    def remove_book(self, title: str) -> None:
        removed = self._library.remove_book(title)
        if not removed:
            logging.info(f'Book with title "{title}" not found.')

    def show_books(self) -> None:
        books = self._library.list_books()
        if not books:
            logging.info("Library is empty.")
            return
        for book in books:
            logging.info(
                f"Title: {book.title}, Author: {book.author}, Year: {book.year}"
            )


def main() -> None:
    library: LibraryInterface = Library()
    manager = LibraryManager(library)

    while True:
        command = input("Enter command (add, remove, show, exit): ").strip().lower()

        match command:
            case "add":
                title = input("Enter book title: ").strip()
                author = input("Enter book author: ").strip()
                year = input("Enter book year: ").strip()
                manager.add_book(title, author, year)
            case "remove":
                title = input("Enter book title to remove: ").strip()
                manager.remove_book(title)
            case "show":
                manager.show_books()
            case "exit":
                break
            case _:
                logging.warning("Invalid command. Please try again.")


if __name__ == "__main__":
    logging.basicConfig(level=logging.DEBUG)
    main()

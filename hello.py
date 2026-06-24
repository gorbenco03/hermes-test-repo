#!/usr/bin/env python3
"""Script de test creat de Hermes Agent."""

def salut(nume: str = "lume") -> str:
    return f"Salut, {nume}! 👋"

if __name__ == "__main__":
    print(salut())
    print(salut("Gorbenco Kirill"))

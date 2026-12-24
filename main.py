import sys


def saludar(nombre: str) -> str:
    return f"Hola, {nombre}. Tu entorno de Python funciona."


def main() -> None:
    nombre = input("¿Cómo te llamas? ").strip() or "desarrollador"
    print(saludar(nombre))
    print("Versión:", sys.version.split()[0])
    print("Entorno:", sys.prefix)


if __name__ == "__main__":
    main()
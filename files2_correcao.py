from pathlib import Path

SENHA_CORRETA = "alberto123"
CAMINHO_ARQUIVO = Path("projetos/notas.txt")


def verificar_senha(senha_esperada: str) -> bool:
    senha_informada = input("Informe a sua senha: ")
    return senha_informada == senha_esperada


def ler_arquivo(caminho: Path) -> str:
    with caminho.open("r", encoding="utf-8") as arquivo:
        return arquivo.read().rstrip()


def main() -> None:
    if not verificar_senha(SENHA_CORRETA):
        raise ValueError("A senha está errada")

    conteudo = ler_arquivo(CAMINHO_ARQUIVO)
    print(conteudo)


if __name__ == "__main__":
    main()
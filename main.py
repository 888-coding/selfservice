from telas.tela_principal import telaPrincipal
from db.init_db import checkDb
from utils import limpar_tela
def main():
    checkDb()
    limpar_tela()
    telaPrincipal()


if __name__ == "__main__":
    main()

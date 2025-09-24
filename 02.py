class Cliente:
    def __init__(self, id_cliente: int, nome: str, email: str):
        self.__id_cliente = id_cliente
        self.__nome = nome    # chama o setter
        self.email = email  # chama o setter

    @property
    def id_cliente(self) -> int:
        return self.__id_cliente
    
    @property
    def nome(self) -> str:
        return self.__nome

    @nome.setter
    def nome(self, novo_nome: str):
        v = str(novo_nome).strip()
        if not v:
            raise ValueError("nome não pode ser vazio")
        self.__nome = v

    @property
    def email(self) -> str:
        return self.__email
    
    @email.setter
    def email(self, novo_email: str):
        v = str(novo_email).strip()
        if not v or "@" not in v:
            raise ValueError("email inválido: deve conter '@' e não pode ser vazio")
        self.__email = v

    def __repr__(self) -> str:
        return f"Cliente(id_cliente={self.id_cliente}, nome='{self.nome}', email='{self.email}')"
class Escolaridade:
    def __init__(self):
        self.__nome = ""

    def get_nome(self):
        return self.__nome
    def set_nome(self, nome):
        self.__nome = nome

# a), e)
class Pessoa:
    def __init__(self):
        self.__escolaridade = None
        self.__naturalidade_ligada_estado = None
        self.__nome = ""

    def get_escolaridade(self):
        return self.__escolaridade
    def set_escolaridade(self, escolaridade):
        self.__escolaridade = escolaridade

    def get_naturalidade_ligada_estado(self):
        return self.__naturalidade_ligada_estado
    def set_naturalidade_ligada_estado(self, naturalidade_ligada_estado):
        self.__naturalidade_ligada_estado = naturalidade_ligada_estado

    def get_nome(self):
        return self.__nome
    def set_nome(self, nome):
        self.__nome = nome


    def get_nome_escolaridade(self):
        if self.__escolaridade is None:
            return "Pessoa sem escolaridade"
        else:
            return self.__escolaridade.get_nome()


    def get_nome_naturalidade(self):
        if self.__naturalidade_ligada_estado is None:
            return "Pessoa sem naturalidade"
        else:
            return self.__naturalidade_ligada_estado.get_nome_estado()

    def get_nome_cidade(self):
        if self.__naturalidade_ligada_estado is None:
            return "Pessoa sem naturalidade"
        else:
            return self.__naturalidade_ligada_estado.get_nome() # retorna o get_nome da classe cidade



class Aluno(Pessoa):
    def __init__(self):
        Pessoa.__init__(self)
        self.__curso = None


    def get_curso(self):
        return self.__curso
    def set_curso(self, curso):
        self.__curso = curso

    def get_estado_aluno_estuda(self):
        if self.__curso is None:
            return "Aluno sem curso"
        else:
            return self.__curso.get_estado_curso()

    def get_cordenador_aluno(self):
        if self.__curso is None:
            return "Aluno sem curso"
        else:
            return self.__curso.get_cordenador().get_nome()


class Professor(Pessoa):
    def __init__(self):
        Pessoa.__init__(self)
        self.__curso = None
        self.__escola = None


    def get_curso(self):
        return self.__curso
    def set_curso(self, curso):
        self.__curso = curso

    def get_escola(self):
        return self.__escola
    def set_escola(self, escola):
        self.__escola = escola


    def get_diretor_professor(self):
        if self.__escola is None:
            return "Professor sem escola"
        else:
            return self.__escola.get_diretor_escola()


    def get_cordenador_professor(self):
        if self.__curso is None:
            return "Professor sem curso"
        else:
            return self.__curso.get_cordenador_curso_professor()

# b)
class Curso:
    def __init__(self):
        self.__cordenador = None # criado aqui
        self.__escola = None
        self.__tipo_ensino = None


    def get_cordenador(self):
        return self.__cordenador
    def set_cordenador(self, cordenador):
        self.__cordenador = cordenador

    def get_escola(self):
        return self.__escola
    def set_escola(self, escola):
        self.__escola = escola

    def get_tipo_ensino(self):
        return self.__tipo_ensino
    def set_tipo_ensino(self, tipo_ensino):
        self.__tipo_ensino = tipo_ensino



    def get_escolaridade_cordenador_curso(self):
        if self.__cordenador is None:
            return "Curso sem cordenador"
        else:
            return self.__cordenador.get_nome_escolaridade()

    def get_estado_curso(self):
        if self.__escola is None:
            return "Curso sem escola"
        else:
            return self.__escola.get_estado_escola()

    def get_cordenador_curso_professor(self):
        if self.__cordenador is None:
            return "Professor sem cordenador"
        else:
            return self.__cordenador.get_nome()

# c)
class Escola:
    def __init__(self):
        self.__diretor = None
        self.__cidade = None

    def get_diretor(self):
        return self.__diretor
    def set_diretor(self, diretor):
        self.__diretor = diretor

    def get_cidade(self):
        return self.__cidade
    def set_cidade(self, cidade):
        self.__cidade = cidade


    def get_escolaridade_diretor_escola(self):
        if self.__diretor is None:
            return "Escola sem diretor"
        else:
            return self.__diretor.get_nome_escolaridade()

    def get_estado_escola(self):
        if self.__cidade is None:
            return "Escola sem cidade"
        else:
            return self.__cidade.get_nome_estado()

    def get_diretor_escola(self):
        if self.__diretor is None:
            return "Escola sem diretor"
        else:
            return self.__diretor.get_nome()


class Estado:
    def __init__(self):
        self.__nome = ""

    def get_nome(self):
        return self.__nome
    def set_nome(self, nome):
        self.__nome = nome

#d), f)
class Cidade:
    def __init__(self):
        self.__nome = ""
        self.__estado = None

    def get_nome(self):
        return self.__nome
    def set_nome(self, nome):
        self.__nome = nome

    def get_estado(self):
        return self.__estado
    def set_estado(self, estado):
        self.__estado = estado


    def get_nome_estado(self):
        if self.__estado is None:
            return "Cidade sem estado"
        else:
            return self.__estado.get_nome()


from codigo.Sistema_Pagamento import Diretor
from rasc_cod_1.revisao import *


# Exercicio a)
def test_retornar_escolaridade_professor():
    escolaridade = Escolaridade()
    escolaridade.set_nome("Doutor")

    professor = Professor()
    professor.set_escolaridade(escolaridade)

    assert professor.get_nome_escolaridade() == "Doutor"


def test_nao_retornar_escolaridade_professor():
    professor = Professor()
    assert professor.get_nome_escolaridade() == "Pessoa sem escolaridade"



# Exercicio b)
def test_retornar_escolaridade_cordenador_curso():
    escolaridade = Escolaridade()
    escolaridade.set_nome("Doutor")

    professor = Professor()
    professor.set_escolaridade(escolaridade)

    curso = Curso()
    curso.set_cordenador(professor)

    assert curso.get_escolaridade_cordenador_curso() == "Doutor"


def test_nao_retornar_escolaridade_cordenador_curso():
    curso = Curso()
    assert curso.get_escolaridade_cordenador_curso() == "Curso sem cordenador"


# Exercicio c)
def test_retornar_escolaridade_diretor_escola():
    escolaridade = Escolaridade()
    escolaridade.set_nome("Doutor")

    professor = Professor()
    professor.set_escolaridade(escolaridade)

    escola = Escola()
    escola.set_diretor(professor)

    assert escola.get_escolaridade_diretor_escola() == "Doutor"

def test_nao_retornar_escolaridade_diretor_escola():
    escola = Escola()
    assert escola.get_escolaridade_diretor_escola() == "Escola sem diretor"


# Exercicio d)
def test_retornar_estado_naturalidade_aluno():
    estado = Estado()
    estado.set_nome("Minas Gerais")

    cidade = Cidade()
    cidade.set_estado(estado)

    aluno = Aluno()
    aluno.set_naturalidade_ligada_estado(cidade)

    assert aluno.get_nome_naturalidade() == "Minas Gerais"


# Exercicio e)
def test_retornar_cidade_professor ():
    cidade = Cidade()
    cidade.set_nome("Juiz de Fora")

    professor = Professor()
    professor.set_naturalidade_ligada_estado(cidade)

    assert professor.get_nome_cidade() == "Juiz de Fora"


# Exercicio f)
def test_retornar_estado_aluno_escola():
    estado = Estado()
    estado.set_nome("Minas Gerais")

    cidade = Cidade()
    cidade.set_estado(estado)

    escola = Escola()
    escola.set_cidade(cidade)

    curso = Curso()
    curso.set_escola(escola)

    aluno = Aluno()
    aluno.set_curso(curso)

    assert aluno.get_estado_aluno_estuda() == "Minas Gerais"


def test_retornar_cordenador_curso_aluno():
    professor = Professor()
    professor.set_nome("Jorge")

    curso = Curso()
    curso.set_cordenador(professor)

    aluno = Aluno()
    aluno.set_curso(curso)

    assert aluno.get_cordenador_aluno() == "Jorge"


def test_retornar_diretor_professor():
    diretor = Professor()
    diretor.set_nome("Carlos")

    escola = Escola()
    escola.set_diretor(diretor)

    professor = Professor()
    professor.set_escola(escola)

    assert professor.get_diretor_professor() == "Carlos"


def test_retornar_cordenador_professor():
    cordenador = Professor()
    cordenador.set_nome("Marcos")

    curso = Curso()
    curso.set_cordenador(cordenador)

    professor = Professor()
    professor.set_curso(curso)

    assert professor.get_cordenador_professor() == "Marcos"
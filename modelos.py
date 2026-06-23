from conexao import conectar

class Aluno:
    def __init__(self, nome, media, ativo=True, id=None, criado_em=None):
        self.id = id
        self.nome = nome
        self.media = media
        self.criado_em = criado_em
        self.ativo = ativo

    def exibir(self):
        texto = f"""
        Código: {self.id}
        Nome: {self.nome}
        Média: {self.media}
        Ativo: {self.ativo}
        Criado_em: {self.criado_em}
        """
        print(texto)

    def salvar(self):
        conexao = conectar()
        cursor = conexao.cursor()
        
        sql = "INSERT INTO aluno (nome, media, ativo) VALUES (%s, %s, %s)"
        cursor.execute(sql, (self.nome, self.media, self.ativo))
        
        conexao.commit()
        conexao.close()

def listar_alunos():
    conexao = conectar()
    cursor = conexao.cursor()

    sql = "SELECT * FROM aluno"
    cursor.execute(sql)

    alunos = []
    for id, nome, media, ativo, criado_em in cursor.fetchall():
        aluno = Aluno(id, nome, media, ativo ,criado_em)
        aluno.append(aluno)

    conexao.close()
    return alunos

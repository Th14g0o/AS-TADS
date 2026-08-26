from app.bd.BDConexao import BDConexao

class CategoriaRepository:
    @staticmethod
    def listar():
        sql = '''
            SELECT id, descricao
            FROM Categoria
            ORDER BY descricao
        '''

        return BDConexao.conexao().cursor().execute(sql).fetchall()

    @staticmethod
    def buscar(id):
        sql = '''
            SELECT id, descricao
            FROM Categoria
            WHERE id=?
        '''

        registro = BDConexao.conexao().cursor().execute(
            sql,
            (id,)
        ).fetchone()

        return {
            'id': registro[0],
            'descricao': registro[1]
        }

    @staticmethod
    def inserir(descricao):
        print(descricao)
        sql = '''
            INSERT INTO Categoria(descricao)
            VALUES(?)
        '''

        conexao = BDConexao.conexao()
        conexao.cursor().execute(sql, (descricao,))
        conexao.commit()

    @staticmethod
    def alterar(id, descricao):
        sql = '''
            UPDATE Categoria
            SET descricao=?
            WHERE id=?
        '''

        conexao = BDConexao.conexao()
        conexao.cursor().execute(
            sql,
            (descricao, id)
        )
        conexao.commit()

    @staticmethod
    def excluir(id):
        sql = '''
            DELETE FROM Categoria
            WHERE id=?
        '''

        conexao = BDConexao.conexao()
        conexao.cursor().execute(sql, (id,))
        conexao.commit()

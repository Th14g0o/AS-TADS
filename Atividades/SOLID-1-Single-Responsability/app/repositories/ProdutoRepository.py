from app.bd.BDConexao import ConexaoSqlite

class ProdutoRepository:
    @staticmethod
    def listar():
        sql = '''
            SELECT
                pro.id,
                pro.descricao,
                pro.preco_unitario,
                pro.quantidade_estoque,
                pro.categoria_id,
                cat.descricao as categoria

            FROM Produto pro

            INNER JOIN Categoria cat
                ON cat.id = pro.categoria_id

            ORDER BY pro.descricao
        '''

        return ConexaoSqlite.conexao().cursor().execute(sql).fetchall()

    @staticmethod
    def buscar(id):
        sql = '''
            SELECT
                pro.id,
                pro.descricao,
                pro.preco_unitario,
                pro.quantidade_estoque,
                pro.categoria_id,
                cat.descricao as categoria

            FROM Produto pro

            INNER JOIN Categoria cat
                ON cat.id = pro.categoria_id

            WHERE pro.id=?
        '''

        registro = ConexaoSqlite.conexao().cursor().execute(sql,(id,)).fetchone()

        return {
            'id': registro[0],
            'descricao': registro[1],
            'preco_unitario': registro[2],
            'quantidade_estoque': registro[3],
            'categoria_id': registro[4],
            'categoria': registro[5]
        }

    @staticmethod
    def inserir(dados):
        sql = '''
            INSERT INTO Produto (
                descricao,
                preco_unitario,
                quantidade_estoque,
                categoria_id
            )
            VALUES (?, ?, ?, ?)
        '''

        conexao = ConexaoSqlite.conexao()
        conexao.cursor().execute(
            sql,
            (
                dados['descricao'],
                dados['preco_unitario'],
                dados['quantidade_estoque'],
                dados['categoria_id']
            )
        )
        conexao.commit()

    @staticmethod
    def alterar(dados):
        sql = '''
            UPDATE Produto
            SET
                descricao=?,
                preco_unitario=?,
                quantidade_estoque=?,
                categoria_id=?
            WHERE id=?
        '''

        conexao = ConexaoSqlite.conexao()
        conexao.cursor().execute(
            sql,
            (
                dados['descricao'],
                dados['preco_unitario'],
                dados['quantidade_estoque'],
                dados['categoria_id'],
                dados['id']
            )
        )
        conexao.commit()

    @staticmethod
    def excluir(id):
        sql = '''
            DELETE FROM Produto
            WHERE id=?
        '''
        conexao = ConexaoSqlite.conexao()
        conexao.cursor().execute(sql,(id,))
        conexao.commit()
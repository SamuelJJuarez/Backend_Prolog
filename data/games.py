from .prolog import PrologConnector

#repositorio de juegos
class GamesRepository:
    #metodos de operacion
    def get_games(self, limit:int)->list:
        #contenedor
        games = []
        
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #obtener registros
        cont = 0
        for game in con.do_query("juego(J,F,C,activo)"):
            #hasta el limite
            if cont > limit:
                break
            
            #obtener datos
            games.append(game)
            
        #retornar registros    
        return games
    
    #verificar si existe
    def game_exists(self, name:str)->bool:
        #realizar query
        con = PrologConnector.get_instance()
        
        #ejecutar la query
        query = con.do_query(f"esJuego({name.lower()})")
        
        #retornar respuesta
        return bool(list(query))
    
    #registrar un juego
    def create_game(self, name:str, date:str, grade:int)->bool:
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #crear registro
        return con.create_fact(f"juego({name.lower()},{date.lower()},{grade},activo)")
        
    #eliminar un juego
    def delete_game(self, name:str)->None:
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #eliminar registro
        return con.retract_fact(f"juego({name.lower()},_,_,_)")
    
    #calificacion superior
    def superior_grade(self, grade:int)->list:
        #contenedor
        games = []
        
        #obtener conexion de prolog
        con = PrologConnector.get_instance()
        
        #obtener los registros
        for game in con.do_query(f"calificacionSuperior({grade},J,Cal)"):
            #añadir juego
            games.append(game)
            
        #retornar juegos
        return games
    
    #calidad precio
    def quality_price(self, grade:int, price:int)->list:
        #contenedor
        games = []
        
        #obtener conexion de prolog
        con = PrologConnector.get_instance()
        
        #obtener los registros
        for game in con.do_query(f"calidadPrecio({grade},{price},J,Cal,PL,PR)"):
            #añadir juego
            games.append(game)
            
        #retornar juegos
        return games
    
    #oferta de verano
    def summer_sale(self)->bool:
        #obtener conexion de prolog
        con = PrologConnector.get_instance()
        
        #realizar la query
        res = con.do_query("ofertaVerano")
        
        #retorar respuesta
        return bool(list(res))
        
    # cambiar estado del juego (eliminación lógica / reactivación)
    def change_game_status(self, name:str, status:str)->bool:
        # obtener conexion
        con = PrologConnector.get_instance()
        
        # ejecutar cambio de estado
        res = con.do_query(f"cambiarEstadoJuego({name.lower()},{status.lower()})")
        
        # retornar respuesta
        return bool(list(res))

    # recomendar juegos del mismo genero
    def recommend_by_genre(self, name:str)->list:
        # obtener conexion
        con = PrologConnector.get_instance()
        
        # ejecutar consulta
        games = []
        for recommendation in con.do_query(f"recomendar_por_genero({name.lower()}, R)"):
            games.append(recommendation["R"])
            
        return games
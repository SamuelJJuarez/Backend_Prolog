from .prolog import PrologConnector

#repositorio de genres
class GenresRepository:
    #metodos de operacion
    def get_genres(self, limit:int)->list:
        #contenedor
        genres = []
        
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #obtener registros
        cont = 0
        for gender in con.do_query("genero(G)"):
            #hasta el limite
            if cont > limit:
                break
            
            #obtener datos
            genres.append(gender)
            
        #retornar registros    
        return genres
    
    #verificar si existe
    def gender_exists(self, name:str)->bool:
        #realizar query
        con = PrologConnector.get_instance()
        
        #ejecutar la query
        query = con.do_query(f"esGenero({name.lower()})")
        
        #retornar respuesta
        return bool(list(query))
    
    #registrar un genero
    def create_gender(self, name:str)->bool:
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #crear registro
        return con.create_fact(f"genero({name.lower()})")
        
    #eliminar un genero
    def delete_gender(self, name:str)->bool:
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #eliminar registro
        return con.retract_fact(f"genero({name.lower()})")
        
    #asignar genero
    def asign_game(self, gender:str, game:str)->bool:        
        #ejecutar asignacion
        con = PrologConnector.get_instance()
        
        #obtener respuesta
        return con.create_fact(f"pertenece({gender.lower()},{game.lower()})")
    
    #quitar genero
    def quit_gender(self, name:str)->bool:
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #eliminar registro
        res = con.do_query(f"quitaGenero({name.lower()})")
        
        #retornar resúesta
        return bool(list(res))
    
    #juegos por genero
    def gender_games(self, name:str)->list:
        #contenedor
        games = []
        
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #obtener registros
        for game in con.do_query(f"perteneceGenero({name.lower()},J)"):
            #obtener datos
            games.append(game)
            
        #retornar registros    
        return games
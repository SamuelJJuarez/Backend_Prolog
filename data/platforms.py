from .prolog import PrologConnector

#repositorio de juegos
class PlatformsRepository:
    #metodos de operacion
    def get_platforms(self, limit:int)->list:
        #contenedor
        platforms = []
        
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #obtener registros
        cont = 0
        for platform in con.do_query("plataforma(P)"):
            #hasta el limite
            if cont > limit:
                break
            
            #obtener datos
            platforms.append(platform)
            
        #retornar registros    
        return platforms
    
    #verificar si existe
    def platform_exists(self, name:str)->bool:
        #realizar query
        con = PrologConnector.get_instance()
        
        #ejecutar la query
        query = con.do_query(f"esPlataforma({name.lower()})")
        
        #retornar respuesta
        return bool(list(query))
    
    #registrar un juego
    def create_platform(self, name:str)->bool:
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #crear registro
        return con.create_fact(f"plataforma({name.lower()})")
        
    #eliminar un juego
    def delete_platform(self, name:str)->bool:
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #crear registro
        return con.retract_fact(f"plataforma({name.lower()})")
    
    #retira plataforma
    def retire_platform(self, name:str)->bool:
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #eliminar registro
        res = con.do_query(f"retiraPlataforma({name.lower()})")
        
        #retornar respuesta
        return bool(list(res))
        
    #asignar juego
    def asign_game(self, platform:str, game:str, price:int)->bool:        
        #ejecutar asignacion
        con = PrologConnector.get_instance()
        #obtener respuesta
        return con.create_fact(f"disponible({platform},{game},{price})")
    
    #juegos por plataforma
    def platform_games(self,name:str)->list:
        #contenedor
        games = []
        
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #obtener registros
        for game in con.do_query(f"estaDisponible({name},J,PR)"):
            #obtener datos
            games.append(game)
            
        #retornar registros    
        return games
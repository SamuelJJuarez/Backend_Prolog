from .prolog import PrologConnector

#repositorio de estudios
class StudiosRepository:
    #metodos de operacion
    def get_studios(self, limit:int)->list:
        #contenedor
        studios = []
        
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #obtener registros
        cont = 0
        for studio in con.do_query("estudio(E)"):
            #hasta el limite
            if cont > limit:
                break
            
            #obtener datos
            studios.append(studio)
            
        #retornar registros    
        return studios
    
    #verificar si existe
    def studio_exists(self, name:str)->bool:
        #realizar query
        con = PrologConnector.get_instance()
        
        #ejecutar la query
        query = con.do_query(f"esEstudio({name.lower()})")
        
        #retornar respuesta
        return bool(list(query))
    
    #registrar un estudio
    def create_studio(self, name:str)->bool:
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #crear registro
        return con.create_fact(f"estudio({name.lower()})")
        
    #eliminar un estudio
    def delete_studio(self, name:str)->bool:
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #eliminar registro
        return con.retract_fact(f"estudio({name.lower()})")
    
    #eliminar un estudio
    def break_studio(self, name:str)->bool:
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #eliminar registro
        res = con.do_query(f"bancarrotaEstudio({name.lower()})")
        
        #retornar resúesta
        return bool(list(res))
        
    #asignar estudio
    def asign_game(self, studio:str, game:str)->bool:        
        #ejecutar asignacion
        con = PrologConnector.get_instance()
        
        #obtener respuesta
        return con.create_fact(f"desarrolla({studio.lower()},{game.lower()})")
    
    #calificacion promedio
    def studio_average(self, name:str)->float:
        #contenedores
        suma = 0
        total = 0
        
        #obtener conexion a prolog
        con = PrologConnector.get_instance()
        
        #realizar la query
        for game in con.do_query(f"estudioCalificacion({name.lower()},C,J)"):
            #añadir juego
            suma += int(game["C"])
            total += 1
            
        #retornar el promedio
        return suma / total if total != 0 else 0
    
    def studio_games(self, name:str)->list:
        #contenedor
        games = []
        
        #obtener conexion
        con = PrologConnector.get_instance()
        
        #obtener registros
        for game in con.do_query(f"esDesarrollado({name.lower()},J)"):
            #obtener datos
            games.append(game)
            
        #retornar registros    
        return games
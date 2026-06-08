from pyswip import Prolog

#clase conectora de prolog
class PrologConnector:
    #conexion
    connection = None
    
    #constructor de clase
    def __init__(self):
        #objeto de conexion
        self.plg = Prolog()

        # Obtener rutas absolutas dinámicas para main.pl y hechos.pl
        import os
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        main_pl_path = os.path.join(base_dir, "main.pl").replace("\\", "/")
        hechos_pl_path = os.path.join(base_dir, "hechos.pl").replace("\\", "/")

        #cargar el archivo principal
        self.plg.consult(main_pl_path)
        
        # Configurar la ruta del archivo de hechos dinámicamente
        list(self.plg.query(f"assertz(facts_file('{hechos_pl_path}'))"))
        
        # Cargar los hechos de hechos.pl si el archivo existe
        if os.path.exists(hechos_pl_path):
            list(self.plg.query(f"consult('{hechos_pl_path}')"))
        
    def do_query(self, query:str):
        #realizar la query
        return self.plg.query(query)
    
    def create_fact(self, fact:str)->bool:
        #añade a la base de hechos
        res = self.plg.query(f"registrarHecho({fact})")
        
        #retornar respuesta
        return bool(list(res))
        
    def retract_fact(self, fact:str)->bool:
        #elimina el registro
        res = self.plg.query(f"eliminarHecho({fact})")
        
        #retornar respuesta
        return bool(list(res))
        
    #metodo singleton
    @classmethod
    def get_instance(cls)->PrologConnector:
        #validar instancia
        if not cls.connection:
            cls.connection = PrologConnector()
            
        #retornar conexion
        return cls.connection
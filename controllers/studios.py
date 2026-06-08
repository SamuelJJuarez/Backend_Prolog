from flask import Blueprint, request, jsonify
from data.studios import StudiosRepository

#router de estudios
studios_router = Blueprint("studios",__name__)

#repositorio
repo = StudiosRepository()

#metodos REST
@studios_router.get("/")
def get_studios():
    #obtener parametro
    limit = request.args.get("limit",5)
    
    #si existe, es un string
    if isinstance(limit,str):
        limit = int(limit)
    
    #obtener estudios
    return repo.get_studios(limit)

@studios_router.get("/games/<string:name>")
def get_studio_games(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #obtener estudios
    return repo.studio_games(name)

@studios_router.get("/average/<string:name>")
def get_studio_average(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #obtener estudios
    return jsonify({"avg. rate":repo.studio_average(name)}), 200

@studios_router.get("/<string:name>")
def studio_exists(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #eliminar estudio
    res = repo.studio_exists(name)
    
    #mensaje de exito
    return jsonify({"msg":"studio exists" if res else "studio doesn't exists"}), 200

@studios_router.post("/")
def create_studio():    
    #validar json
    if not request.is_json:
        return jsonify({"detail":"not json content"}), 422
    
    #obtener datos
    data = request.get_json()
    
    #crear registro
    repo.create_studio(**data)
    
    #mensaje de exito
    return jsonify({"msg":"studio created!!"}), 200

@studios_router.post("/asign")
def asign_game():
    #validar json
    if not request.is_json:
        return jsonify({"detail":"not json content"}), 422
    
    #obtener datos
    data = request.get_json()
    
    #crear registro
    res = repo.asign_game(**data)
    
    #validar respuesta
    if not res:
        return jsonify({"detail":"game or studio doesn't exist"}), 404
    
    #mensaje de exito
    return jsonify({"msg":"asignment done!!"}), 200

@studios_router.delete("/break/<string:name>")
def break_Studio(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #eliminar estudio
    repo.break_studio(name)
    
    #mensaje de exito
    return jsonify({"msg":"studio has broken!!"}), 200

@studios_router.delete("/<string:name>")
def delete_Studio(name=""):
    #validar nombre
    if not name:
        return jsonify({"msg":"nothing to do"}), 200
    
    #eliminar estudio
    repo.delete_studio(name)
    
    #mensaje de exito
    return jsonify({"msg":"studio deleted!!"}), 200